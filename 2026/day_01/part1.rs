use std::fs;
use std::collections::HashMap;
use std::cmp::Reverse;

fn main() {
    let input = fs::read_to_string("../inputs/day_01.txt").unwrap();
    let mut count: HashMap<&str, i64> = HashMap::new();

    for x in input.lines() {
        *(count.entry(x).or_insert(0)) += 1;
    }
    
    let mut v: Vec<(&str, i64)> = count.into_iter().collect();
    v.sort_by_key(|(_, n)| Reverse(*n));
    let top_3: Vec<i64> = (&v[..3]).iter().map(|x| x.0.parse().unwrap()).collect();
    println!("{:}", top_3.into_iter().product::<i64>());
}