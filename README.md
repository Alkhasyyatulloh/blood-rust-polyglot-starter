# Blood + Rust Polyglot Starter

![Animated demo](demo.gif)

A mixed-language starter that implements one small spec twice — once in
[Blood](https://github.com/anomalyco/blood) (pre-alpha, MIT) and once in
Rust — then cross-checks that both programs print the identical report.

```text
blood-pulse pages=22 score=849
```

## Why

Blood is an early pre-alpha language that compiles to native code and
WebAssembly, with compile-time ownership checks, structured concurrency,
and incremental `check`/`test`. Rust is the stable workhorse. Putting the
same spec in both is a fast, honest way to learn Blood's syntax while
keeping a Rust reference implementation you already trust.

## Layout

| Path | What |
| --- | --- |
| `blood/main.blood` | Blood implementation + 3 inline `test` blocks |
| `blood/package.blood` | Blood package manifest (`blood_pulse`) |
| `rust/src/main.rs` | Rust twin (std-only, no dependencies) + 3 unit tests |
| `rust/Cargo.toml` | Cargo manifest |
| `scripts/cross-check.sh` | Runs both, diffs the output, fails on mismatch |

The shared spec:

- `page_count(rows, per_page)` — ceiling division, `0` when `per_page` is `0`.
- `pulse_score(views, likes, shares)` — `views/100 + likes*3 + shares*10`,
  capped at `1000`.

## Install

Blood (Linux x86-64 needs glibc 2.27+ and Clang 16+; inspect the installer
before running it — it verifies SHA-256 checksums fail-closed):

```sh
curl -fsSL https://blood-lang.org/install.sh -o install.sh
# inspect install.sh first, then:
sh install.sh
export PATH="$HOME/.blood/bin:$PATH"
blood --version
```

Rust: install via [rustup](https://rustup.rs/) (minimal profile is enough).

## Usage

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

## Verified results

Verified locally on 2027-01-01 (Linux x86-64, Clang 23.1.8):

- Blood `0.0.29 (#60aab0c7)`: `blood check` ok, `blood lint` 0 findings,
  `blood test` 3 passed / 0 failed, `blood run` prints the report above.
- Rust `1.101.0` / Cargo `1.101.0`: `cargo test` 3 passed / 0 failed,
  `cargo run` prints the identical report.
- `scripts/cross-check.sh`: `cross-check: MATCH`.

Blood is pre-alpha with no backward compatibility before 1.0, so expect
syntax and stdlib changes between releases; pin the version you tested.

## FAQ

**Is this an official Blood or Rust project?** No. It is an independent
learning starter. Blood is by anomalyco (MIT); Rust is by the Rust project.

**Can I copy the layout for my own polyglot repo?** Yes — MIT, keep the
attribution below.

## Donate

If this starter saved you time, you can support the author via PayPal:
**alkhasyatulloh14@gmail.com**

## Attribution

Created by Al Kh. Blood language and toolchain by
[anomalyco/blood](https://github.com/anomalyco/blood) (MIT). Rust by the
Rust project (MIT/Apache-2.0). This repository is not affiliated with or
endorsed by either project.

## License

MIT — see [LICENSE](LICENSE).
