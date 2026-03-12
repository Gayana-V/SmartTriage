from __future__ import annotations

import csv
from dataclasses import dataclass
from typing import Literal


Specialization = Literal["TRAUMA", "CARDIO", "GENERAL"]


@dataclass(frozen=True)
class Patient:
    pid: str
    severity: int
    arrival: int
    treatment: int
    spec: Specialization


def load_patients(csv_file: str) -> list[Patient]:
    patients: list[Patient] = []
    with open(csv_file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        required_cols = {
            "patient_id",
            "severity",
            "arrival_time",
            "treatment_time",
            "required_specialization",
        }
        if not reader.fieldnames or not required_cols.issubset(set(reader.fieldnames)):
            raise ValueError(
                "Invalid CSV format. Required columns: "
                + ", ".join(sorted(required_cols))
            )

        for r in reader:
            spec = r["required_specialization"].strip().upper()
            if spec not in ("TRAUMA", "CARDIO", "GENERAL"):
                raise ValueError(f"Invalid specialization: {spec!r}")

            patients.append(
                Patient(
                    pid=r["patient_id"],
                    severity=int(r["severity"]),
                    arrival=int(r["arrival_time"]),
                    treatment=int(r["treatment_time"]),
                    spec=spec,  # type: ignore[assignment]
                )
            )

    return sorted(patients, key=lambda p: p.arrival)


def _priority(p: Patient, time: int) -> float:
    waiting = max(0, time - p.arrival)
    return ((p.severity**1.5) * (waiting + 1)) / max(1, p.treatment)


def _choose_patient(queue: list[Patient], time: int) -> Patient | None:
    if not queue:
        return None
    best = max(queue, key=lambda p: _priority(p, time))
    queue.remove(best)
    return best


def solve(patients: list[Patient]) -> list[dict]:
    trauma_q: list[Patient] = []
    cardio_q: list[Patient] = []
    general_q: list[Patient] = []

    doctor_free: dict[str, int] = {"Doctor_T": 0, "Doctor_C": 0, "Doctor_G": 0}

    i = 0
    time = 0
    schedule: list[dict] = []

    while i < len(patients) or trauma_q or cardio_q or general_q:
        while i < len(patients) and patients[i].arrival <= time:
            p = patients[i]
            if p.spec == "TRAUMA":
                trauma_q.append(p)
            elif p.spec == "CARDIO":
                cardio_q.append(p)
            else:
                general_q.append(p)
            i += 1

        for doc in doctor_free:
            if doctor_free[doc] > time:
                continue

            patient: Patient | None = None

            if doc == "Doctor_T":
                if trauma_q:
                    patient = _choose_patient(trauma_q, time)
                elif general_q:
                    patient = _choose_patient(general_q, time)
            elif doc == "Doctor_C":
                if cardio_q:
                    patient = _choose_patient(cardio_q, time)
                elif general_q:
                    patient = _choose_patient(general_q, time)
            else:  # Doctor_G
                all_patients = trauma_q + cardio_q + general_q
                if all_patients:
                    patient = max(all_patients, key=lambda p: _priority(p, time))
                    if patient in trauma_q:
                        trauma_q.remove(patient)
                    elif patient in cardio_q:
                        cardio_q.remove(patient)
                    else:
                        general_q.remove(patient)

            if patient:
                start = max(time, patient.arrival)
                end = start + patient.treatment
                doctor_free[doc] = end
                schedule.append(
                    {
                        "patient_id": patient.pid,
                        "doctor_id": doc,
                        "start_time": start,
                        "end_time": end,
                    }
                )

        next_times: list[int] = []
        if i < len(patients):
            next_times.append(patients[i].arrival)
        next_times.extend(list(doctor_free.values()))
        future_times = [t for t in next_times if t > time]
        time = min(future_times) if future_times else time + 1

    if len(schedule) != len(patients):
        raise RuntimeError(
            f"Scheduling incomplete: scheduled={len(schedule)} patients={len(patients)}"
        )

    return schedule


def compute_risk(schedule: list[dict], patients: list[Patient]) -> int:
    pmap = {p.pid: p for p in patients}
    risk = 0
    for s in schedule:
        p = pmap[s["patient_id"]]
        wait = int(s["start_time"]) - p.arrival
        risk += p.severity * wait
    return int(risk)


def build_submission(schedule: list[dict], patients: list[Patient]) -> dict:
    return {
        "treatments": sorted(schedule, key=lambda x: x["start_time"]),
        "estimated_total_risk": compute_risk(schedule, patients),
    }

