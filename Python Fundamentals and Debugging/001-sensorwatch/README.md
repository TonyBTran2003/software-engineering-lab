# Assignment 001 — SensorWatch

**Phase 01:** Python Fundamentals and Debugging  
**Difficulty:** Beginner  
**Version:** 0.1.0 (starter)  
**Estimated practice time:** 20–30 minutes

## Internal technical documentation

SensorWatch is a fictional equipment temperature monitoring application. It calculates the average of recorded temperatures and determines equipment status from the most recent reading. All readings are numeric temperatures in degrees Celsius. The demo in `main.py` uses a nonempty list of readings.

### Repository files

- `sensor.py`: Temperature calculation and status logic.
- `main.py`: Application entry point and console output.

### Function specifications

#### `calculate_average(readings)`

Accepts a list of numeric readings and returns their arithmetic mean without truncating fractional values. Returns `0.0` when the list is empty. The application displays the result to two decimal places.

#### `get_status(temperature)`

Accepts a numeric temperature and returns one of the following strings:

| Temperature (°C) | Expected status |
|---|---|
| Below 20 | `COLD` |
| 20 to below 30 | `NORMAL` |
| 30 or higher | `ALERT` |

## Getting started

Python 3 is required. No third-party packages are needed.

From this directory, run:

```bash
python3 main.py
```

The starter application contains intentional defects. Record the original output before making changes.

## Engineering tickets

### BUG-001 — Incorrect average temperature

**Priority:** High

Operators report that displayed averages are sometimes lower than the actual average.

Acceptance criteria:

- [ ] `[21, 25, 30]` produces an average that displays as `25.33`.
- [ ] `[10, 11]` returns `10.5`.
- [ ] An empty list returns `0.0`.
- [ ] Negative and decimal readings are handled correctly.

### BUG-002 — Incorrect equipment status

**Priority:** High

Equipment sometimes reports `NORMAL` despite reaching an unsafe temperature.

Acceptance criteria:

| Input | Expected result |
|---|---|
| 19 | `COLD` |
| 20 | `NORMAL` |
| 29 | `NORMAL` |
| 29.9 | `NORMAL` |
| 30 | `ALERT` |
| 31 | `ALERT` |

### FEAT-001 — Maximum temperature tracking

**Priority:** Normal

The operations team wants to display the highest temperature recorded during a monitoring session. Complete after both bug tickets.

Implement `get_max_temperature(readings)` in `sensor.py` and integrate it into `main.py`.

Acceptance criteria:

- [ ] Return the highest reading in a nonempty list.
- [ ] Return `None` for an empty list.
- [ ] Support negative temperatures (e.g. `[-8, -2, -5]` returns `-2`).
- [ ] Display the maximum temperature in the console output.
- [ ] Preserve existing functionality.

## Expected output after all tickets are completed

```text
Average temperature: 25.33 C
Latest temperature: 30 C
Equipment status: ALERT
Maximum temperature: 30 C
```

## Development workflow

1. Read the documentation and reproduce the original behavior.
2. Investigate BUG-001 and explain its root cause before implementing a fix.
3. Verify the acceptance criteria and repeat for BUG-002.
4. Implement FEAT-001 and test its edge cases.
5. Submit your changes and test evidence for code review.
6. Address feedback and commit the final solution.

## Definition of done

For each ticket, be prepared to explain the observed behavior, expected behavior, root cause (for bugs), changes made, and tests performed. No solutions are provided in this starter package.
