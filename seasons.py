from datetime import date
import sys
import inflect

p = inflect.engine()


def calculate_minutes(birth_date, today):
    difference = today - birth_date
    return difference.days * 24 * 60


def convert_minutes(minutes):
    words = p.number_to_words(minutes, andword="", comma="")
    return words.capitalize() + " minutes"


def main():
    birthdate = input("Date of Birth: ")

    try:
        birth_date = date.fromisoformat(birthdate)

        if birth_date.isoformat() != birthdate:
            raise ValueError

    except ValueError:
        sys.exit("Invalid date")

    today = date.today()
    minutes = calculate_minutes(birth_date, today)

    print(convert_minutes(minutes))


if __name__ == "__main__":
    main()