import pytest

def get_college_details(name, location, courses, fees):
    return {
        "name": name,
        "location": location,
        "courses": courses,
        "fees": fees
    }

# --- Test cases for pytest ---
@pytest.mark.parametrize(
    "name, location, courses, fees, expected",
    [
        # 1. Normal input
        ("ABC College", "Delhi", ["B.Tech", "MBA"], 50000,
         {"name": "ABC College", "location": "Delhi", "courses": ["B.Tech", "MBA"], "fees": 50000}),
        # 2. College with no courses
        ("XYZ College", "Mumbai", [], 30000,
         {"name": "XYZ College", "location": "Mumbai", "courses": [], "fees": 30000}),
        # 3. College with one course
        ("LMN College", "Kolkata", ["B.Sc"], 25000,
         {"name": "LMN College", "location": "Kolkata", "courses": ["B.Sc"], "fees": 25000}),
        # 4. College with multiple courses
        ("PQR College", "Bangalore", ["B.Tech", "M.Tech", "MBA"], 75000,
         {"name": "PQR College", "location": "Bangalore", "courses": ["B.Tech", "M.Tech", "MBA"], "fees": 75000}),
        # 5. College name empty
        ("", "Chennai", ["BCA", "BBA"], 40000,
         {"name": "", "location": "Chennai", "courses": ["BCA", "BBA"], "fees": 40000}),
        # 6. Location empty
        ("DEF College", "", ["B.Com", "BBA"], 35000,
         {"name": "DEF College", "location": "", "courses": ["B.Com", "BBA"], "fees": 35000}),
        # 7. Fees zero
        ("GHI College", "Hyderabad", ["B.Tech"], 0,
         {"name": "GHI College", "location": "Hyderabad", "courses": ["B.Tech"], "fees": 0}),
        # 8. Fees negative
        ("JKL College", "Pune", ["MBA"], -10000,
         {"name": "JKL College", "location": "Pune", "courses": ["MBA"], "fees": -10000}),
        # 9. Course names with extra spaces
        ("MNO College", "Delhi", [" B.Tech ", " MBA "], 60000,
         {"name": "MNO College", "location": "Delhi", "courses": [" B.Tech ", " MBA "], "fees": 60000}),
        # 10. All empty strings and empty courses
        ("", "", [], 0,
         {"name": "", "location": "", "courses": [], "fees": 0}),
        # 11. Fees as large number
        ("QRS College", "Jaipur", ["B.Tech", "MBA"], 1000000,
         {"name": "QRS College", "location": "Jaipur", "courses": ["B.Tech", "MBA"], "fees": 1000000}),
        # 12. Courses with special characters
        ("TUV College", "Kochi", ["B.Tech@", "#MBA"], 45000,
         {"name": "TUV College", "location": "Kochi", "courses": ["B.Tech@", "#MBA"], "fees": 45000}),
        # 13. Courses with numeric names
        ("WXY College", "Patna", ["Course1", "Course2"], 50000,
         {"name": "WXY College", "location": "Patna", "courses": ["Course1", "Course2"], "fees": 50000}),
        # 14. Single character college name
        ("A", "Delhi", ["B.Tech"], 20000,
         {"name": "A", "location": "Delhi", "courses": ["B.Tech"], "fees": 20000}),
        # 15. Location with spaces
        ("College1", "New Delhi", ["BBA"], 30000,
         {"name": "College1", "location": "New Delhi", "courses": ["BBA"], "fees": 30000}),
        # 16. Courses list with duplicates
        ("College2", "Chennai", ["B.Tech", "B.Tech", "MBA"], 70000,
         {"name": "College2", "location": "Chennai", "courses": ["B.Tech", "B.Tech", "MBA"], "fees": 70000}),
    ]
)
def test_get_college_details(name, location, courses, fees, expected):
    assert get_college_details(name, location, courses, fees) == expected