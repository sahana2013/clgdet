def get_college_details(name, location, courses, fees):
    return {
        "name": name,
        "location": location,
        "courses": courses,
        "fees": fees
    }


if __name__ == "__main__":
    print("Enter College Details")

    name = input("Enter College Name: ")
    location = input("Enter Location: ")

    courses_input = input("Enter Courses (comma separated): ")
    courses = [course.strip() for course in courses_input.split(",")]

    fees = int(input("Enter Fees: "))

    details = get_college_details(name, location, courses, fees)

    print("\n--- College Details ---")
    print("College Name:", details["name"])
    print("Location:", details["location"])
    print("Courses:", details["courses"])
    print("Fees:", details["fees"])