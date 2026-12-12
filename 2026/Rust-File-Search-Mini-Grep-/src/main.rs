use std::env;
use std::fs;

fn main() {

    let args: Vec<String> = env::args().collect();

    if args.len() < 3 {
        println!("Usage: cargo run <word> <file>");
        return;
    }

    let query = &args[1];
    let filename = &args[2];

    let contents = fs::read_to_string(filename)
        .expect("Could not read file");

    for line in contents.lines() {
        if line.contains(query) {
            println!("{}", line);
        }
    }
}