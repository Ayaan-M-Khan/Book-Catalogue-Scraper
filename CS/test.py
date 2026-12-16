from pathlib import Path
from runpy import run_path

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "bank_account.py"

if __name__ == "__main__":
    run_path(str(EXAMPLE), run_name="__main__")
else:
    from examples.bank_account import BankAccount
