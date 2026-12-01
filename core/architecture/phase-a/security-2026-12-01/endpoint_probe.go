package main

import (
	"context"
	"encoding/json"
	"fmt"
	"net/http"
	"net/http/httptest"
	"os"
	"strings"
	"time"

	"go.opentelemetry.io/otel/exporters/otlp/otlpmetric/otlpmetrichttp"
	"go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp"
	"go.opentelemetry.io/otel/sdk/metric/metricdata"
	"go.opentelemetry.io/otel/sdk/resource"
	sdktrace "go.opentelemetry.io/otel/sdk/trace"
)

type observation struct {
	Signal string `json:"signal"`
	Case   string `json:"case"`
	Path   string `json:"path,omitempty"`
	Error  string `json:"error,omitempty"`
}

func probe(signal, name, suffix string) observation {
	result := observation{Signal: signal, Case: name}
	paths := make(chan string, 1)
	server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		select {
		case paths <- r.URL.Path:
		default:
		}
		w.Header().Set("Content-Type", "application/x-protobuf")
		w.WriteHeader(http.StatusOK)
	}))
	defer server.Close()
	ctx, cancel := context.WithTimeout(context.Background(), 5*time.Second)
	defer cancel()
	endpoint := server.URL + suffix
	if signal == "trace" {
		options := []otlptracehttp.Option{otlptracehttp.WithEndpointURL(endpoint), otlptracehttp.WithRetry(otlptracehttp.RetryConfig{Enabled: false})}
		if name == "bare-host" {
			options = []otlptracehttp.Option{otlptracehttp.WithEndpoint(strings.TrimPrefix(server.URL, "http://")), otlptracehttp.WithInsecure(), otlptracehttp.WithRetry(otlptracehttp.RetryConfig{Enabled: false})}
		}
		exporter, err := otlptracehttp.New(ctx, options...)
		if err != nil {
			result.Error = err.Error()
			return result
		}
		provider := sdktrace.NewTracerProvider(sdktrace.WithSyncer(exporter))
		_, span := provider.Tracer("endpoint-probe").Start(ctx, "request")
		span.End()
		if err := provider.Shutdown(ctx); err != nil {
			result.Error = err.Error()
			return result
		}
	} else {
		options := []otlpmetrichttp.Option{otlpmetrichttp.WithEndpointURL(endpoint), otlpmetrichttp.WithRetry(otlpmetrichttp.RetryConfig{Enabled: false})}
		if name == "bare-host" {
			options = []otlpmetrichttp.Option{otlpmetrichttp.WithEndpoint(strings.TrimPrefix(server.URL, "http://")), otlpmetrichttp.WithInsecure(), otlpmetrichttp.WithRetry(otlpmetrichttp.RetryConfig{Enabled: false})}
		}
		exporter, err := otlpmetrichttp.New(ctx, options...)
		if err != nil {
			result.Error = err.Error()
			return result
		}
		data := metricdata.ResourceMetrics{
			Resource: resource.Empty(),
			ScopeMetrics: []metricdata.ScopeMetrics{{Metrics: []metricdata.Metrics{{
				Name: "probe", Data: metricdata.Gauge[int64]{DataPoints: []metricdata.DataPoint[int64]{{Value: 1}}},
			}}}},
		}
		if err := exporter.Export(ctx, &data); err != nil {
			result.Error = err.Error()
			return result
		}
		if err := exporter.Shutdown(ctx); err != nil {
			result.Error = err.Error()
			return result
		}
	}
	select {
	case result.Path = <-paths:
	case <-ctx.Done():
		result.Error = fmt.Sprintf("no export request: %v", ctx.Err())
	}
	return result
}

func main() {
	var results []observation
	failed := false
	for _, signal := range []string{"trace", "metric"} {
		defaultPath := "/v1/traces"
		if signal == "metric" {
			defaultPath = "/v1/metrics"
		}
		for _, tc := range []struct{ name, suffix string }{{"bare-host", ""}, {"pathless", ""}, {"explicit-default", defaultPath}, {"explicit-custom", "/custom"}, {"explicit-root", "/"}} {
			result := probe(signal, tc.name, tc.suffix)
			results = append(results, result)
			failed = failed || result.Error != ""
		}
	}
	if err := json.NewEncoder(os.Stdout).Encode(results); err != nil {
		panic(err)
	}
	if failed {
		os.Exit(1)
	}
}
