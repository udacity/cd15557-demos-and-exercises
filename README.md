# Data Modeling and Transformation with dbt: Demos and Exercises

This repository holds the demo project and the hands-on exercises for the course.

## What's here

- **`demos/streaming/`**: the music-streaming dbt project used in the demo videos. Run it yourself to follow along.
- **One folder per exercise topic**, each with two subfolders:
  - **`*-starter/`**: your starting point. Its `README.md` explains the scenario and your tasks.
  - **`solution/`**: a complete, working version. Try the exercise on your own before you open it.

Most exercises are small dbt projects built on a public-library dataset (books, loans, and genres). The dynamic templates exercise uses plain Python and Jinja instead of dbt.

## Running the exercises

The workspace already has dbt and a local DuckDB database set up, so you don't need to install or configure anything.

Open a terminal, move into the folder you want to work in, and follow its `README.md`. For a dbt project, that usually starts with:

```bash
dbt seed   # load the raw CSV files
dbt run    # build the models
```

Run dbt commands from inside the starter, solution, or demo folder, because each one is its own dbt project.

## License

See [LICENSE.md](LICENSE.md).
