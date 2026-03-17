# SmartTriage ER Optimizer

## Overview

**SmartTriage ER Optimizer** is an intelligent scheduling system for emergency rooms.  
It simulates patient arrivals and assigns them to available doctors while minimizing the overall **Emergency Room (ER) risk**.

The goal is to ensure that **critical patients receive treatment as quickly as possible**.

### ER Risk Definition

Total ER Risk is calculated as:

Total Risk = Σ (severity × waiting_time)

Where:

- **severity** → urgency level of a patient  
- **waiting_time** → time between patient arrival and treatment start  

Lower total risk means **high-severity patients wait less time**, improving emergency care efficiency.

---

# Algorithm

## Strategy: Priority-Based Greedy Scheduling with Event Simulation

The system uses a **Greedy scheduling algorithm combined with discrete event simulation**.

Instead of checking every possible schedule (which is computationally expensive), the algorithm **makes the best decision at each moment** based on a dynamic priority score.

---

# Core Algorithm Flow

### 1. Load Patient Data

Patient data is read from a CSV file containing:

```csv
patient_id,severity,arrival_time,treatment_time,required_specialization
```

Each row is converted into a `Patient` object and sorted by **arrival time**.

---

### 2. Event-Driven Simulation

The system simulates the ER timeline.

At each moment:

1. Newly arriving patients are added to waiting queues.  
2. If a doctor becomes free, the system assigns the best patient.  
3. Time jumps to the next important event:
   - next patient arrival
   - next doctor becoming free  

This **event-based simulation** avoids unnecessary time steps and keeps the system efficient.

---

### 3. Priority Score Calculation

When choosing the next patient, the algorithm calculates a **priority score**:

```
Priority Score = (severity × (waiting_time + 1)) / treatment_time
```

This formula ensures:

- **Higher severity patients get priority**
- **Patients waiting longer move up the queue**
- **Shorter treatments are preferred**, improving throughput

Small numerical adjustments are added as **tie-breakers** to ensure deterministic selection.

---

### 4. Multi-Queue Patient Management

Patients are placed into queues based on specialization:

- **TRAUMA queue**
- **CARDIO queue**
- **GENERAL queue**

---

### 5. Doctor Assignment Logic

The system simulates **three doctors**:

| Doctor | Specialization |
|------|------|
| Doctor_T | Trauma specialist |
| Doctor_C | Cardio specialist |
| Doctor_G | General physician |

Assignment rules:

**Doctor_T (Trauma Doctor)**  
- Treats **TRAUMA patients first**  
- If none available → treats **GENERAL patients**

**Doctor_C (Cardio Doctor)**  
- Treats **CARDIO patients first**  
- If none available → treats **GENERAL patients**

**Doctor_G (General Doctor)**  
- Can treat **patients from any queue**  
- Selects the **highest priority patient globally**

This design helps **balance workload and prevent bottlenecks**.

---

### 6. Scheduling Treatment

Once a patient is selected:

```
start_time = max(current_time, arrival_time)
end_time = start_time + treatment_time
```

The doctor becomes unavailable until `end_time`.

Each treatment assignment is stored in the final schedule.

---

# Risk Calculation

After scheduling all patients, the system calculates total ER risk.

```
Risk = severity × waiting_time
```

Where:

```
waiting_time = start_time − arrival_time
```

The risk values for all patients are summed to produce the **estimated total ER risk**.

---

# Output Format

The scheduler produces a JSON file called:

```
submission.json
```

Example output:

```json
{
  "treatments": [
    {
      "patient_id": "P1",
      "doctor_id": "Doctor_T",
      "start_time": 0,
      "end_time": 8
    },
    {
      "patient_id": "P2",
      "doctor_id": "Doctor_C",
      "start_time": 2,
      "end_time": 6
    }
  ],
  "estimated_total_risk": 55
}
```

Where:

- **treatments** → complete treatment schedule  
- **estimated_total_risk** → total ER risk score  

---

# Project Structure

```
SmartTriage/
│
├── triage_sample.csv      # Input dataset
├── scheduler.py           # Main scheduling algorithm
├── submission.json        # Generated output
└── README.md              # Project documentation
```

---

# Running the Program

## Requirements

- Python 3.7+
- No external libraries required

---

## Step 1: Prepare Dataset

Create a CSV file:

```
triage_sample.csv
```

Example:

```csv
patient_id,severity,arrival_time,treatment_time,required_specialization
P1,5,0,8,TRAUMA
P2,3,2,4,CARDIO
P3,4,3,6,TRAUMA
P4,2,5,3,GENERAL
```

---

## Step 2: Run the Scheduler

```
python scheduler.py
```

---

## Step 3: Output Generated

The program generates:

```
submission.json
```

containing the optimized treatment schedule and risk score.

---

# Time Complexity

The algorithm performs:

- Sorting patients by arrival time → **O(n log n)**
- Repeated priority selection from queues → **O(n)** per assignment

Overall complexity is approximately:

```
O(n²)
```

This is efficient for **ER-scale datasets (hundreds of patients)**.

---

# Why This Approach Works

### Greedy Decision Making

At every decision point, the algorithm chooses the **patient with the highest priority score**, minimizing immediate risk accumulation.

---

### Specialization Awareness

Doctors prioritize patients matching their specialization, ensuring **efficient use of expertise**.

---

### Load Balancing

The **General doctor acts as a flexible resource**, reducing queue buildup when specialized doctors are busy.

---

# Key Features

- Priority-based patient scheduling  
- Specialization-aware doctor assignment  
- Event-driven ER simulation  
- Risk minimization objective  
- Deterministic scheduling output  

---

# Future Improvements

Potential enhancements:

- Heap-based priority queues for **O(n log n)** performance
- Predictive scheduling using **machine learning**
- Multiple hospital resource simulation
- Real-time ER dashboard visualization

---

# Author

   Gayana V 
**CodeX Team**  
Hackathon Project — 2026
