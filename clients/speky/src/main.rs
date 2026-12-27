fn main() {
    if let Err(error) = speky_client::run() {
        eprintln!("SPEKY could not start: {error}");
        std::process::exit(1);
    }
}
