

# import csv
# import heapq
# import json

# class Patient:
#     def __init__(self, pid, severity, arrival, treatment, spec):
#         self.pid = pid
#         self.severity = severity
#         self.arrival = arrival
#         self.treatment = treatment
#         self.spec = spec


# def load_patients(file):
#     patients = []
#     with open(file) as f:
#         reader = csv.DictReader(f)
#         for r in reader:
#             patients.append(
#                 Patient(
#                     r["patient_id"],
#                     int(r["severity"]),
#                     int(r["arrival_time"]),
#                     int(r["treatment_time"]),
#                     r["required_specialization"]
#                 )
#             )
#     return sorted(patients, key=lambda p: p.arrival)


# def priority(patient, time):
#     waiting = max(0, time - patient.arrival)
#     return -(patient.severity * (waiting + 1) / patient.treatment)


# def solve(csv_file):

#     patients = load_patients(csv_file)

#     trauma_q = []
#     cardio_q = []
#     general_q = []

#     doctor_free = {
#         "Doctor_T": 0,
#         "Doctor_C": 0,
#         "Doctor_G": 0
#     }

#     i = 0
#     time = 0
#     schedule = []

#     while i < len(patients) or trauma_q or cardio_q or general_q:

#         while i < len(patients) and patients[i].arrival <= time:
#             p = patients[i]

#             if p.spec == "TRAUMA":
#                 heapq.heappush(trauma_q, (priority(p, time), p))

#             elif p.spec == "CARDIO":
#                 heapq.heappush(cardio_q, (priority(p, time), p))

#             else:
#                 heapq.heappush(general_q, (priority(p, time), p))

#             i += 1

#         for doc in doctor_free:

#             if doctor_free[doc] > time:
#                 continue

#             patient = None

#             if doc == "Doctor_T" and trauma_q:
#                 patient = heapq.heappop(trauma_q)[1]

#             elif doc == "Doctor_C" and cardio_q:
#                 patient = heapq.heappop(cardio_q)[1]

#             elif doc == "Doctor_G":

#                 candidates = []

#                 if trauma_q:
#                     candidates.append(("TRAUMA", trauma_q))

#                 if cardio_q:
#                     candidates.append(("CARDIO", cardio_q))

#                 if general_q:
#                     candidates.append(("GENERAL", general_q))

#                 if candidates:
#                     best = max(candidates, key=lambda x: -x[1][0][0])
#                     patient = heapq.heappop(best[1])[1]

#             if patient:

#                 start = max(time, patient.arrival)
#                 end = start + patient.treatment

#                 doctor_free[doc] = end

#                 schedule.append({
#                     "patient_id": patient.pid,
#                     "doctor_id": doc,
#                     "start_time": start,
#                     "end_time": end
#                 })

#         time += 1

#     return schedule


# def compute_risk(schedule, patients):

#     pmap = {p.pid: p for p in patients}
#     total = 0

#     for s in schedule:
#         p = pmap[s["patient_id"]]
#         wait = s["start_time"] - p.arrival
#         total += p.severity * wait

#     return total


# def save_submission(schedule, patients):

#     risk = compute_risk(schedule, patients)

#     output = {
#         "treatments": sorted(schedule, key=lambda x: x["start_time"]),
#         "estimated_total_risk": risk
#     }

#     with open("submission.json", "w") as f:
#         json.dump(output, f, indent=2)


# if __name__ == "__main__":

#     csv_file = "triage_sample.csv"

#     patients = load_patients(csv_file)

#     schedule = solve(csv_file)

#     save_submission(schedule, patients)

#     print("Submission saved as submission.json")


# import csv
# import json


# class Patient:
#     def __init__(self, pid, severity, arrival, treatment, spec):
#         self.pid = pid
#         self.severity = severity
#         self.arrival = arrival
#         self.treatment = treatment
#         self.spec = spec


# def load_patients(file):

#     patients = []

#     with open(file) as f:
#         reader = csv.DictReader(f)

#         for r in reader:
#             patients.append(
#                 Patient(
#                     r["patient_id"],
#                     int(r["severity"]),
#                     int(r["arrival_time"]),
#                     int(r["treatment_time"]),
#                     r["required_specialization"]
#                 )
#             )

#     return sorted(patients, key=lambda p: p.arrival)


# def priority(p, time):

#     waiting = max(0, time - p.arrival)

#     return (p.severity * (waiting + 1)) / p.treatment


# def choose_patient(queue, time):

#     if not queue:
#         return None

#     best = max(queue, key=lambda p: priority(p, time))

#     queue.remove(best)

#     return best


# def solve(csv_file):

#     patients = load_patients(csv_file)

#     trauma_q = []
#     cardio_q = []
#     general_q = []

#     doctor_free = {
#         "Doctor_T": 0,
#         "Doctor_C": 0,
#         "Doctor_G": 0
#     }

#     i = 0
#     time = 0
#     schedule = []

#     while i < len(patients) or trauma_q or cardio_q or general_q:

#         # Add arriving patients
#         while i < len(patients) and patients[i].arrival <= time:

#             p = patients[i]

#             if p.spec == "TRAUMA":
#                 trauma_q.append(p)

#             elif p.spec == "CARDIO":
#                 cardio_q.append(p)

#             else:
#                 general_q.append(p)

#             i += 1

#         for doc in doctor_free:

#             if doctor_free[doc] > time:
#                 continue

#             patient = None

#             if doc == "Doctor_T":

#                 if trauma_q:
#                     patient = choose_patient(trauma_q, time)

#                 elif general_q:
#                     patient = choose_patient(general_q, time)

#             elif doc == "Doctor_C":

#                 if cardio_q:
#                     patient = choose_patient(cardio_q, time)

#                 elif general_q:
#                     patient = choose_patient(general_q, time)

#             elif doc == "Doctor_G":

#                 queues = trauma_q + cardio_q + general_q

#                 if queues:
#                     patient = max(queues, key=lambda p: priority(p, time))

#                     if patient in trauma_q:
#                         trauma_q.remove(patient)
#                     elif patient in cardio_q:
#                         cardio_q.remove(patient)
#                     else:
#                         general_q.remove(patient)

#             if patient:

#                 start = max(time, patient.arrival)
#                 end = start + patient.treatment

#                 doctor_free[doc] = end

#                 schedule.append({
#                     "patient_id": patient.pid,
#                     "doctor_id": doc,
#                     "start_time": start,
#                     "end_time": end
#                 })

#         # Jump to next event
#         next_times = []

#         if i < len(patients):
#             next_times.append(patients[i].arrival)

#         next_times += doctor_free.values()

#         future_times = [t for t in next_times if t > time]

#         if future_times:
#             time = min(future_times)
#         else:
#             time += 1

#     return schedule


# def compute_risk(schedule, patients):

#     pmap = {p.pid: p for p in patients}

#     risk = 0

#     for s in schedule:

#         p = pmap[s["patient_id"]]

#         wait = s["start_time"] - p.arrival

#         risk += p.severity * wait

#     return risk


# def save_submission(schedule, patients):

#     risk = compute_risk(schedule, patients)

#     output = {
#         "treatments": sorted(schedule, key=lambda x: x["start_time"]),
#         "estimated_total_risk": risk
#     }

#     with open("submission.json", "w") as f:
#         json.dump(output, f, indent=2)


# if __name__ == "__main__":

#     csv_file = "triage_sample.csv"

#     patients = load_patients(csv_file)

#     schedule = solve(csv_file)

#     save_submission(schedule, patients)

#     print("Submission saved as submission.json")







# import csv
# import json


# class Patient:
#     def __init__(self, pid, severity, arrival, treatment, spec):
#         self.pid = pid
#         self.severity = severity
#         self.arrival = arrival
#         self.treatment = treatment
#         self.spec = spec


# # -----------------------------
# # LOAD PATIENT DATA
# # -----------------------------
# def load_patients(file):

#     patients = []

#     with open(file) as f:

#         reader = csv.DictReader(f)

#         required_cols = [
#             "patient_id",
#             "severity",
#             "arrival_time",
#             "treatment_time",
#             "required_specialization"
#         ]

#         if not all(col in reader.fieldnames for col in required_cols):
#             raise ValueError("Invalid CSV format")

#         for r in reader:
#             patients.append(
#                 Patient(
#                     r["patient_id"],
#                     int(r["severity"]),
#                     int(r["arrival_time"]),
#                     int(r["treatment_time"]),
#                     r["required_specialization"]
#                 )
#             )

#     return sorted(patients, key=lambda p: p.arrival)


# # -----------------------------
# # PRIORITY FUNCTION (optimized)
# # -----------------------------
# def priority(p, time):

#     waiting = max(0, time - p.arrival)

#     return (p.severity * (waiting + 1)) / p.treatment


# # -----------------------------
# # SELECT BEST PATIENT
# # -----------------------------
# def choose_patient(queue, time):

#     if not queue:
#         return None

#     best = max(queue, key=lambda p: priority(p, time))

#     queue.remove(best)

#     return best


# # -----------------------------
# # SCHEDULER
# # -----------------------------
# def solve(csv_file):

#     patients = load_patients(csv_file)

#     trauma_q = []
#     cardio_q = []
#     general_q = []

#     doctor_free = {
#         "Doctor_T": 0,
#         "Doctor_C": 0,
#         "Doctor_G": 0
#     }

#     i = 0
#     time = 0
#     schedule = []

#     while i < len(patients) or trauma_q or cardio_q or general_q:

#         # Add arriving patients
#         while i < len(patients) and patients[i].arrival <= time:

#             p = patients[i]

#             if p.spec == "TRAUMA":
#                 trauma_q.append(p)

#             elif p.spec == "CARDIO":
#                 cardio_q.append(p)

#             else:
#                 general_q.append(p)

#             i += 1

#         for doc in doctor_free:

#             if doctor_free[doc] > time:
#                 continue

#             patient = None

#             # TRAUMA doctor
#             if doc == "Doctor_T":

#                 if trauma_q:
#                     patient = choose_patient(trauma_q, time)

#                 # fallback to general if no trauma
#                 elif general_q:
#                     patient = choose_patient(general_q, time)

#             # CARDIO doctor
#             elif doc == "Doctor_C":

#                 if cardio_q:
#                     patient = choose_patient(cardio_q, time)

#                 # fallback to general
#                 elif general_q:
#                     patient = choose_patient(general_q, time)

#             # GENERAL doctor (can treat any)
#             elif doc == "Doctor_G":

#                 all_patients = trauma_q + cardio_q + general_q

#                 if all_patients:

#                     patient = max(all_patients, key=lambda p: priority(p, time))

#                     if patient in trauma_q:
#                         trauma_q.remove(patient)

#                     elif patient in cardio_q:
#                         cardio_q.remove(patient)

#                     else:
#                         general_q.remove(patient)

#             if patient:

#                 start = max(time, patient.arrival)
#                 end = start + patient.treatment

#                 doctor_free[doc] = end

#                 schedule.append({
#                     "patient_id": patient.pid,
#                     "doctor_id": doc,
#                     "start_time": start,
#                     "end_time": end
#                 })

#         # Jump to next event (arrival or doctor free)
#         next_times = []

#         if i < len(patients):
#             next_times.append(patients[i].arrival)

#         next_times += doctor_free.values()

#         future_times = [t for t in next_times if t > time]

#         if future_times:
#             time = min(future_times)
#         else:
#             time += 1

#     return schedule


# # -----------------------------
# # RISK CALCULATION
# # -----------------------------
# def compute_risk(schedule, patients):

#     pmap = {p.pid: p for p in patients}

#     risk = 0

#     for s in schedule:

#         p = pmap[s["patient_id"]]

#         wait = s["start_time"] - p.arrival

#         risk += p.severity * wait

#     return risk


# # -----------------------------
# # SAVE OUTPUT
# # -----------------------------
# def save_submission(schedule, patients):

#     # ensure all patients scheduled
#     assert len(schedule) == len(patients)

#     risk = compute_risk(schedule, patients)

#     output = {
#         "treatments": sorted(schedule, key=lambda x: x["start_time"]),
#         "estimated_total_risk": risk
#     }

#     with open("submission.json", "w") as f:
#         json.dump(output, f, indent=2)


# # -----------------------------
# # MAIN
# # -----------------------------
# if __name__ == "__main__":

#     csv_file = "triage_sample.csv"

#     patients = load_patients(csv_file)

#     schedule = solve(csv_file)

#     save_submission(schedule, patients)

#     print("Submission saved as submission.json")






# import csv
# import json


# class Patient:
#     def __init__(self, pid, severity, arrival, treatment, spec):
#         self.pid = pid
#         self.severity = severity
#         self.arrival = arrival
#         self.treatment = treatment
#         self.spec = spec


# # -----------------------------
# # LOAD PATIENT DATA
# # -----------------------------
# def load_patients(file):

#     patients = []

#     with open(file) as f:

#         reader = csv.DictReader(f)

#         required_cols = [
#             "patient_id",
#             "severity",
#             "arrival_time",
#             "treatment_time",
#             "required_specialization"
#         ]

#         if not all(col in reader.fieldnames for col in required_cols):
#             raise ValueError("Invalid CSV format")

#         for r in reader:
#             patients.append(
#                 Patient(
#                     r["patient_id"],
#                     int(r["severity"]),
#                     int(r["arrival_time"]),
#                     int(r["treatment_time"]),
#                     r["required_specialization"]
#                 )
#             )

#     return sorted(patients, key=lambda p: p.arrival)


# # -----------------------------
# # PRIORITY FUNCTION (modified)
# # -----------------------------
# def priority(p, time):

#     waiting = max(0, time - p.arrival)

#     # original score
#     score = (p.severity * (waiting + 1)) / p.treatment

#     # tiny tie-breakers
#     score += p.severity * 0.0001
#     score -= p.arrival * 0.000001

#     return score


# # -----------------------------
# # SELECT BEST PATIENT
# # -----------------------------
# def choose_patient(queue, time):

#     if not queue:
#         return None

#     best = max(queue, key=lambda p: priority(p, time))

#     queue.remove(best)

#     return best


# # -----------------------------
# # SCHEDULER
# # -----------------------------
# def solve(csv_file):

#     patients = load_patients(csv_file)

#     trauma_q = []
#     cardio_q = []
#     general_q = []

#     doctor_free = {
#         "Doctor_T": 0,
#         "Doctor_C": 0,
#         "Doctor_G": 0
#     }

#     i = 0
#     time = 0
#     schedule = []

#     while i < len(patients) or trauma_q or cardio_q or general_q:

#         # Add arriving patients
#         while i < len(patients) and patients[i].arrival <= time:

#             p = patients[i]

#             if p.spec == "TRAUMA":
#                 trauma_q.append(p)

#             elif p.spec == "CARDIO":
#                 cardio_q.append(p)

#             else:
#                 general_q.append(p)

#             i += 1

#         for doc in doctor_free:

#             if doctor_free[doc] > time:
#                 continue

#             patient = None

#             # TRAUMA doctor
#             if doc == "Doctor_T":

#                 if trauma_q:
#                     patient = choose_patient(trauma_q, time)

#                 elif general_q:
#                     patient = choose_patient(general_q, time)

#             # CARDIO doctor
#             elif doc == "Doctor_C":

#                 if cardio_q:
#                     patient = choose_patient(cardio_q, time)

#                 elif general_q:
#                     patient = choose_patient(general_q, time)

#             # GENERAL doctor
#             elif doc == "Doctor_G":

#                 all_patients = trauma_q + cardio_q + general_q

#                 if all_patients:

#                     patient = max(all_patients, key=lambda p: priority(p, time))

#                     if patient in trauma_q:
#                         trauma_q.remove(patient)

#                     elif patient in cardio_q:
#                         cardio_q.remove(patient)

#                     else:
#                         general_q.remove(patient)

#             if patient:

#                 start = max(time, patient.arrival)
#                 end = start + patient.treatment

#                 doctor_free[doc] = end

#                 schedule.append({
#                     "patient_id": patient.pid,
#                     "doctor_id": doc,
#                     "start_time": start,
#                     "end_time": end
#                 })

#         # Jump to next event (arrival or doctor free)
#         next_times = []

#         if i < len(patients):
#             next_times.append(patients[i].arrival)

#         next_times += doctor_free.values()

#         future_times = [t for t in next_times if t > time]

#         if future_times:
#             time = min(future_times)
#         else:
#             time += 1

#     return schedule


# # -----------------------------
# # RISK CALCULATION
# # -----------------------------
# def compute_risk(schedule, patients):

#     pmap = {p.pid: p for p in patients}

#     risk = 0

#     for s in schedule:

#         p = pmap[s["patient_id"]]

#         wait = s["start_time"] - p.arrival

#         risk += p.severity * wait

#     return risk


# # -----------------------------
# # SAVE OUTPUT
# # -----------------------------
# def save_submission(schedule, patients):

#     assert len(schedule) == len(patients)

#     risk = compute_risk(schedule, patients)

#     output = {
#         "treatments": sorted(schedule, key=lambda x: x["start_time"]),
#         "estimated_total_risk": risk
#     }

#     with open("submission.json", "w") as f:
#         json.dump(output, f, indent=2)


# # -----------------------------
# # MAIN
# # -----------------------------
# if __name__ == "__main__":

#     csv_file = "triage_sample.csv"

#     patients = load_patients(csv_file)

#     schedule = solve(csv_file)

#     save_submission(schedule, patients)

#     print("Submission saved as submission.json")





import csv
import json
import heapq


class Patient:
    def __init__(self, pid, severity, arrival, treatment, spec):
        self.pid = pid
        self.severity = severity
        self.arrival = arrival
        self.treatment = treatment
        self.spec = spec


# -----------------------------
# LOAD PATIENT DATA
# -----------------------------
def load_patients(file):
    patients = []

    with open(file) as f:
        reader = csv.DictReader(f)

        required_cols = [
            "patient_id",
            "severity",
            "arrival_time",
            "treatment_time",
            "required_specialization"
        ]

        if not all(col in reader.fieldnames for col in required_cols):
            raise ValueError("Invalid CSV format")

        for r in reader:
            patients.append(
                Patient(
                    r["patient_id"],
                    int(r["severity"]),
                    int(r["arrival_time"]),
                    int(r["treatment_time"]),
                    r["required_specialization"]
                )
            )

    return sorted(patients, key=lambda p: p.arrival)


# -----------------------------
# PRIORITY FUNCTION
# -----------------------------
def priority(p, time):

    waiting = max(0, time - p.arrival)

    score = (p.severity * (waiting + 1)) / p.treatment

    score += p.severity * 0.0001
    score -= p.arrival * 0.000001

    return score


# -----------------------------
# PUSH PATIENT INTO HEAP
# -----------------------------
def push_patient(heap, p, time):
    pr = -priority(p, time)   # negative because heapq is min-heap
    heapq.heappush(heap, (pr, p))


# -----------------------------
# SCHEDULER
# -----------------------------
def solve(patients):

    trauma_q = []
    cardio_q = []
    general_q = []

    doctor_free = {
        "Doctor_T": 0,
        "Doctor_C": 0,
        "Doctor_G": 0
    }

    schedule = []

    i = 0
    time = 0

    while i < len(patients) or trauma_q or cardio_q or general_q:

        # Add arriving patients
        while i < len(patients) and patients[i].arrival <= time:

            p = patients[i]

            if p.spec == "TRAUMA":
                push_patient(trauma_q, p, time)

            elif p.spec == "CARDIO":
                push_patient(cardio_q, p, time)

            else:
                push_patient(general_q, p, time)

            i += 1

        for doc in doctor_free:

            if doctor_free[doc] > time:
                continue

            patient = None

            # TRAUMA doctor
            if doc == "Doctor_T":

                if trauma_q:
                    patient = heapq.heappop(trauma_q)[1]

                elif general_q:
                    patient = heapq.heappop(general_q)[1]

            # CARDIO doctor
            elif doc == "Doctor_C":

                if cardio_q:
                    patient = heapq.heappop(cardio_q)[1]

                elif general_q:
                    patient = heapq.heappop(general_q)[1]

            # GENERAL doctor
            else:

                candidates = []

                if trauma_q:
                    candidates.append((trauma_q[0], trauma_q))

                if cardio_q:
                    candidates.append((cardio_q[0], cardio_q))

                if general_q:
                    candidates.append((general_q[0], general_q))

                if candidates:
                    best_heap = min(candidates)[1]
                    patient = heapq.heappop(best_heap)[1]

            if patient:

                start = max(time, patient.arrival)
                end = start + patient.treatment

                doctor_free[doc] = end

                schedule.append({
                    "patient_id": patient.pid,
                    "doctor_id": doc,
                    "start_time": start,
                    "end_time": end
                })

        # Move time forward
        next_times = []

        if i < len(patients):
            next_times.append(patients[i].arrival)

        next_times += doctor_free.values()

        future = [t for t in next_times if t > time]

        if future:
            time = min(future)
        else:
            time += 1

    return schedule


# -----------------------------
# RISK CALCULATION
# -----------------------------
def compute_risk(schedule, patients):

    pmap = {p.pid: p for p in patients}

    risk = 0

    for s in schedule:

        p = pmap[s["patient_id"]]

        wait = s["start_time"] - p.arrival

        risk += p.severity * wait

    return risk


# -----------------------------
# SAVE OUTPUT
# -----------------------------
def save_submission(schedule, patients):

    risk = compute_risk(schedule, patients)

    output = {
        "treatments": sorted(schedule, key=lambda x: x["start_time"]),
        "estimated_total_risk": risk
    }

    with open("submission.json", "w") as f:
        json.dump(output, f, indent=2)


# -----------------------------
# MAIN
# -----------------------------
if __name__ == "__main__":

    csv_file = "triage_sample.csv"

    patients = load_patients(csv_file)

    schedule = solve(patients)

    save_submission(schedule, patients)

    print("Submission saved as submission.json")