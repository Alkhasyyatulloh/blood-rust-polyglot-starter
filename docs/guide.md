# Illustrated Guide — Blood + Rust Polyglot Starter

![Banner](../assets/banner.png)

![Visual guide](../assets/guide.png)

## Step 1 · Install Blood

Requirements: Linux x86-64, glibc 2.27+, Clang 16+.

```sh
curl -fsSL https://blood-lang.org/install.sh -o install.sh
# inspect install.sh first, then:
sh install.sh
export PATH="$HOME/.blood/bin:$PATH"
blood --version   # verified: 0.0.29 (#60aab0c7)
```

## Step 2 · Install Rust

```sh
# via https://rustup.rs (minimal profile)
cargo --version   # verified: 1.101.0
```

## Step 3 · Test, run, cross-check

```sh
cd blood && blood check && blood test && blood run
cd ../rust && cargo test && cargo run
cd .. && ./scripts/cross-check.sh
```

Exact verified output:

```text
blood-pulse pages=22 score=849
cross-check: MATCH
```

![Architecture](../assets/architecture.png)

![Blood vs Rust](../assets/comparison.png)

> Blood is pre-alpha with no backward compatibility before 1.0.
> Pin `0.0.29` and re-run the cross-check after upgrading.

Donate via PayPal: **alkhasyatulloh14@gmail.com** ·
Attribution: Blood by anomalyco (MIT), Rust by the Rust project.
