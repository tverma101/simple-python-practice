pub fn process_scores(scores: &[i32]) -> Result<Vec<i32>, String> {
    scores
        .iter()
        .map(|&s| {
            if s < 0 {
                Err(format!("negative score: {}", s))
            } else {
                Ok(s)
            }
        })
        .filter(|r| match r {
            Ok(v) => *v <= 100,
            Err(_) => true,
        })
        .map(|r| r.map(|v| v * 2))
        .collect::<Result<Vec<i32>, String>>()
}
