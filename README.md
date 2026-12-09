# Week 12 CI Lab

The calculator implements addition, subtraction, and multiplication. Run the same commands as GitHub Actions from the repository root:

```sh
python -m pip install -r requirements.txt
python -m unittest discover -v
```

The Python Tests workflow runs after every push. Its Actions run shows the outcome of dependency installation and unittest discovery.
