#![forbid(unsafe_code)]

use std::env;
use std::io::{self, Write};
use std::process::ExitCode;

use mitnc::{render, DEFAULT_COPYRIGHT};

const USAGE: &str = "Usage: mitnc [--copyright \"YEAR HOLDER\"]";

fn main() -> ExitCode {
    let args: Vec<String> = env::args().skip(1).collect();
    let copyright = match args.as_slice() {
        [] => DEFAULT_COPYRIGHT,
        [flag] if flag == "--help" || flag == "-h" => {
            println!("{USAGE}");
            return ExitCode::SUCCESS;
        }
        [flag, copyright]
            if flag == "--copyright"
                && !copyright.trim().is_empty()
                && !copyright.contains(['\r', '\n']) =>
        {
            copyright
        }
        _ => {
            eprintln!("{USAGE}");
            return ExitCode::FAILURE;
        }
    };

    match io::stdout().lock().write_all(render(copyright).as_bytes()) {
        Ok(()) => ExitCode::SUCCESS,
        Err(error) if error.kind() == io::ErrorKind::BrokenPipe => ExitCode::SUCCESS,
        Err(error) => {
            eprintln!("mitnc: {error}");
            ExitCode::FAILURE
        }
    }
}
