//! Rust twin of the Blood example in `../blood/main.blood`.
//! Same spec, same output; `scripts/cross-check.sh` diffs the two.

pub fn page_count(rows: u64, per_page: u64) -> u64 {
    if per_page == 0 {
        return 0;
    }
    rows.div_ceil(per_page)
}

pub fn pulse_score(views: u64, likes: u64, shares: u64) -> u64 {
    (views / 100 + likes * 3 + shares * 10).min(1000)
}

pub fn report() -> String {
    format!(
        "blood-pulse pages={} score={}",
        page_count(535, 25),
        pulse_score(41_900, 120, 7)
    )
}

fn main() {
    println!("{}", report());
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn pagination_rounds_up() {
        assert_eq!(page_count(535, 25), 22);
        assert_eq!(page_count(0, 25), 0);
        assert_eq!(page_count(10, 0), 0);
    }

    #[test]
    fn pulse_score_is_capped() {
        assert_eq!(pulse_score(41_900, 120, 7), 849);
        assert_eq!(pulse_score(1_000_000, 1000, 1000), 1000);
    }

    #[test]
    fn report_matches_the_blood_twin() {
        assert_eq!(report(), "blood-pulse pages=22 score=849");
    }
}
