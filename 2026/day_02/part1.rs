use std::fs;

fn main() {
    let waypoints: Vec<char> = "roygbv".chars().collect();
    let input = fs::read_to_string("../inputs/day_02.txt").unwrap();

    let mut start: usize = 0;
    let mut i: usize = 0;
    let mut steps: Vec<usize> = Vec::new();

    let program: Vec<char> = input.chars().collect();
    
    for instr in &program {

        while waypoints[i%waypoints.len()] != *instr || i == start {
            i += 1;
        }
        steps.push(i - start);
        start = i;
    }
    
    println!("{}", steps.iter().sum::<usize>());
}