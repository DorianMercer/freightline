"""Admin commands."""
import sys

from . import db, reports


def main(argv=None):
    argv = argv or sys.argv[1:]
    conn = db.connect("instance/freightline.db")
    if argv and argv[0] == "carriers":
        print(reports.carrier_load(conn))
    else:
        print("usage: python -m freightline.cli carriers")


if __name__ == "__main__":
    main()
