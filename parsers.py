from typing import List, Optional

from models import Action, StudentAction, EmployeeAction
from validators import validate_date


FIELD_SEPARATOR = ";"


def parse_line(line: str) -> Optional[Action]:
    if not isinstance(line, str):
        return None

    stripped = line.strip()
    if not stripped or stripped.startswith("#"):
        return None

    parts = [p.strip() for p in stripped.split(FIELD_SEPARATOR)]
    date = validate_date(parts[0]) if len(parts) in (2, 3, 4) else None
    if date is None:
        return None

    result: Optional[Action] = None
    try:
        if len(parts) == 2:
            result = Action(date=date, plate=parts[1])
        elif len(parts) == 3:
            result = StudentAction(
                date=date,
                plate=parts[1],
                student_id=parts[2],
            )
        else:
            result = EmployeeAction(
                date=date,
                plate=parts[1],
                employee_id=parts[2],
                department=parts[3],
            )
    except ValueError:
        return None
    return result


def parse_file(filepath: str) -> List[Action]:
    actions = []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            for line in f:
                action = parse_line(line)
                if action is not None:
                    actions.append(action)
    except FileNotFoundError:
        print(f"error: file not found: {filepath}")
    except IOError as e:
        print(f"error: cannot read file: {e}")
    return actions


def parse_string(text: str) -> List[Action]:
    actions = []
    for line in text.splitlines():
        action = parse_line(line)
        if action is not None:
            actions.append(action)
    return actions
