# First-form translation demonstration

Run the bounded English-to-Spanish A1 sample from the repository root:

```sh
python3 translation/first_form/demo.py
```

The command prints a new output string-table artifact and its complete
translation receipt. The building lane is the named translator unit. This is a
proof of concept over the demonstration string set, not live ingress.

Run the focused checks with:

```sh
python3 -m unittest discover -s translation/first_form -p 'test_*.py'
```
