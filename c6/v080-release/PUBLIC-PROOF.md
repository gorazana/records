# Hosted public release proof (prepared, not dispatched)

Source authority: Core `1732258b21761fb34f91f35c1bc6329e2555caa2`. The proof uses the released CLI, an isolated home, empty Go/npm/browser caches, no private settings or token, public checksum database and immutable tag assertion. It tests bare HTTP separately before adding Defender, calls migrate and modules:apply explicitly, seeds through the genuine seeder and tests the real login/Home authorization (including a valid ungranted control account). The unchanged Core browser and bare-HTTP fixtures are included.

Before the companion releases, the proof deliberately installs the immutable, already accepted public Defender candidate via its Go pseudo-version. This is **not** a stable Defender v0.5.0 release proof. Repeat against stable tag after owner tags all companions.

Activate the prepared workflow by publishing the exact hosted-public-install.yml content to .github/workflows/c6-public-v080.yml on this records branch only after Core dispatch 47635570268 is green, the tag job passed, and public tag v0.8.0 was verified at 1732258. No Core main change or actual companion release is performed by this proof.
