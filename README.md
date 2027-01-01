<p align="center"><img src="assets/banner.png" alt="Blood + Rust Polyglot Starter banner" width="100%"></p>

# Blood + Rust Polyglot Starter

![License: MIT](https://img.shields.io/badge/license-MIT-green)
![Blood](https://img.shields.io/badge/Blood-0.0.29%20pre--alpha-red)
![Rust](https://img.shields.io/badge/Rust-1.101-orange)
![Tests](https://img.shields.io/badge/tests-3%20%2B%203%20passed-brightgreen)
![Cross-check](https://img.shields.io/badge/cross--check-MATCH-teal)

![Animated demo](demo.gif)

**One spec. Two languages. Identical output — cross-checked.**

A mixed-language starter that implements one small spec twice — once in
[Blood](https://github.com/anomalyco/blood) (pre-alpha, MIT) and once in
Rust — then diffs both programs to prove they print the identical report:

```text
blood-pulse pages=22 score=849
```

## Why this repo

Blood is an early pre-alpha systems language (native + WebAssembly,
compile-time ownership checks without lifetime annotations, effects in
signatures, incremental `check`/`test`). Rust is the stable workhorse.
Writing the same spec in both is a fast, honest way to learn Blood while
keeping a Rust reference implementation you already trust — and the
cross-check script fails loudly the moment the two drift apart.

## Architecture

![Architecture diagram](assets/architecture.png)

| Piece | Role |
| --- | --- |
| Shared spec | `page_count()` + `pulse_score()`, one contract |
| `blood/main.blood` | Blood implementation, 3 inline tests |
| `rust/src/main.rs` | Rust twin, std-only, 3 unit tests |
| `scripts/cross-check.sh` | Runs both, diffs output, `MATCH` or fail |

## Blood vs Rust at a glance

![Blood vs Rust comparison](assets/comparison.png)

| | Blood | Rust |
| --- | --- | --- |
| Status | Pre-alpha `0.0.29`, breaking changes expected | Stable `1.101` |
| Ownership | Compile-time checks, no lifetime syntax | Borrow checker + lifetimes |
| Effects | Declared with `needs` in the signature | Convention / type system |
| Tests in this repo | 3 inline `test` blocks | 3 unit tests |
| Output | `blood-pulse pages=22 score=849` | `blood-pulse pages=22 score=849` |

## Visual guide — zero to MATCH in 3 steps

![Visual guide](assets/guide.png)

### Step 1 · Install Blood

Linux x86-64 needs glibc 2.27+ and Clang 16+. Inspect the installer
before running it (it verifies SHA-256 checksums fail-closed):

```sh
curl -fsSL https://blood-lang.org/install.sh -o install.sh
# inspect install.sh first, then:
sh install.sh
export PATH="$HOME/.blood/bin:$PATH"
blood --version
```

### Step 2 · Install Rust

Install via [rustup](https://rustup.rs/) — the minimal profile is
enough. The Rust twin is std-only with zero dependencies.

```sh
cargo --version
```

### Step 3 · Run both and cross-check

```sh
# Blood side
cd blood
blood check
blood test
blood run

# Rust side
cd ../rust
cargo test
cargo run

# Both, diffed
cd ..
./scripts/cross-check.sh
```

Expected output, exactly:

```text
blood-pulse pages=22 score=849
cross-check: MATCH
```

Full walkthrough: [docs/guide.md](docs/guide.md).

## The shared spec

- `page_count(rows, per_page)` — ceiling division, `0` when
  `per_page` is `0`.
- `pulse_score(views, likes, shares)` — `views/100 + likes*3 +
  shares*10`, capped at `1000`.

## Project structure

```text
blood-rust-polyglot-starter/
├── assets/
│   ├── banner.png          # README header visual
│   ├── architecture.png    # flow diagram
│   ├── comparison.png      # Blood vs Rust table visual
│   └── guide.png           # 3-step visual guide
├── blood/
│   ├── main.blood          # Blood implementation + 3 tests
│   ├── package.blood       # Blood package manifest
│   └── AGENTS.md           # Blood toolchain notes
├── rust/
│   ├── Cargo.toml
│   └── src/main.rs         # Rust twin + 3 unit tests
├── scripts/
│   └── cross-check.sh      # run both, diff, MATCH or fail
├── tools/
│   └── make_assets.py      # regenerates every visual above
├── docs/guide.md           # full illustrated walkthrough
├── demo.gif                # animated terminal demo
├── LICENSE
└── README.md
```

## Verified results

Verified locally on 2027-01-01 (Linux x86-64, Clang 23.1.8):

- Blood `0.0.29 (#60aab0c7)`: `blood check` ok, `blood lint`
  0 findings, `blood test` **3 passed / 0 failed**, `blood run`
  prints `blood-pulse pages=22 score=849`.
- Rust `1.101.0` / Cargo `1.101.0`: `cargo test`
  **3 passed / 0 failed**, `cargo run` prints the identical report.
- `scripts/cross-check.sh`: `cross-check: MATCH`.

> **Pre-alpha disclaimer:** Blood has no backward compatibility
> before 1.0. Syntax and stdlib APIs can change between releases —
> pin the version you tested (`0.0.29` here) and re-run the
> cross-check after every upgrade.

## Roadmap

- [ ] Add a WebAssembly build of both sides and compare module size
- [ ] Grow the spec: JSON output via Blood `@derive` vs Rust serde-free writer
- [ ] CI workflow running `blood test`, `cargo test`, and cross-check
- [ ] Track Blood releases and note breaking changes per version

## FAQ

**Is this an official Blood or Rust project?**
No. It is an independent learning starter, not affiliated with or
endorsed by either project.

**Why mix two languages in one repo?**
To learn Blood against a trusted Rust baseline. The diff is the
teacher: any behavioral drift fails the cross-check immediately.

**Can I copy this layout for my own polyglot repo?**
Yes — MIT. Keep the attribution below.

**The visuals look generated. Are they screenshots?**
No. Banner, diagrams, guide panels, and `demo.gif` are original
dark-panel graphics generated by `tools/make_assets.py` (Pillow).
The commands and output shown are the real verified ones above.

## Donate

If this starter saved you time, you can support the author via
PayPal: **alkhasyatulloh14@gmail.com**

## Attribution

Created by Al Kh. Blood language and toolchain by
[anomalyco/blood](https://github.com/anomalyco/blood) (MIT). Rust by
the Rust project (MIT/Apache-2.0). Visuals are original to this repo.

## License

MIT — see [LICENSE](LICENSE).
