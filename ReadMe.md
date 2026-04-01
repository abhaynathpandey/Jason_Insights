# 🔍 JSON User Data Insights with SQLite

##  Project Overview

This project fetches user data from a public API and performs **data analysis using SQLite and Python**.

It generates meaningful insights such as:

* Username patterns
* Phone number formats
* Geographic distribution
* Company buzzwords
* Distance between users

---

##  Features

* Fetches live data from:

  * https://jsonplaceholder.typicode.com/users
* Stores data in an **in-memory SQLite database**
* Performs **5 real-world data analyses**
* Uses **Haversine formula** for geographic calculations
* Beginner-friendly and easy to understand

---

##  Technologies Used

* Python 3
* SQLite3
* JSON
* urllib (for API requests)
* Math module

---

##  Project Structure

```
json_insights/
│── insights.py     # Main analysis script
│── main.py         # Data ingestion + CSV + DB storage
│── README.md       # Project documentation
```

---

##  How to Run

  1. Activate virtual environment (optional)

```bash
source myenv/bin/activate
```

   2. Run the insights script

```bash
python insights.py
```

---

  Sample Output

The script prints structured insights like:

    Username Analysis

* Detects patterns like dots, underscores
* Calculates average length

   Phone Number Analysis

* Counts digits
* Detects extensions (`x1234`)

   Geographic Analysis 🌍

* Calculates distance from (0°, 0°)
* Identifies farthest users

  Company Buzzwords

* Finds most frequent words in company taglines

   Closest User Pairs

* Uses **Haversine formula**
* Finds nearest and farthest users

---

  Key Insights Generated

* Most usernames follow a **firstname.lastname pattern**
* Many users have **phone extensions (corporate numbers)**
* Users are **globally distributed**
* Company descriptions contain **common corporate buzzwords**
* Even closest users are geographically far apart

---

 Haversine Formula Used

The project uses the Haversine formula to calculate distance between two coordinates:

```
distance = 2 * R * arcsin(√a)
```

Where:

* R = Earth's radius (6371 km)
* a = trigonometric calculation using latitude & longitude

---

  Notes

* Database is created **in-memory (`:memory:`)** → data is not saved after program ends
* API data is **static (mock data)** from JSONPlaceholder
* No external dependencies required

---

 Use Cases

* Beginner data analysis project
* Python + SQL practice
* Interview project for data roles
* Understanding real-world data patterns

---



---

Output Status

```
✅ Analysis Complete — 5 meaningful insights generated!
```


