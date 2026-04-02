def compute_metrics(scores):
    if not scores:
        return 0, "F", "High"
    
    avg_score = sum(scores) / len(scores)
    
    if avg_score >= 70:
        grade, risk = "A", "Low"
    elif avg_score >= 60:
        grade, risk = "B", "Low"
    elif avg_score >= 50:
        grade, risk = "C", "Moderate"
    elif avg_score >= 40:
        grade, risk = "D", "Moderate"
    else:
        grade, risk = "F", "High"
        
    return round(avg_score, 2), grade, risk

def get_valid_score(unit_name):
    while True:
        try:
            score = float(input(f"Enter score for {unit_name}: "))
            if score < 0 or score > 100:
                print("Error: Score must be between 0 and 100.")
                continue
            return score
        except ValueError:
            print("Error: Invalid input. Please enter a numerical score.")

def register_student(records):
    student_id = input("Enter Student ID: ").strip()
    if not student_id:
        print("Error: Student ID cannot be empty.")
        return
    if student_id in records:
        print("Error: A student with this ID already exists.")
        return

    name = input("Enter Student Name: ").strip()
    if not name:
        print("Error: Student name cannot be empty.")
        return

    units = []
    scores = []
    
    while True:
        unit_name = input("Enter Unit Name (or type 'done' to finish): ").strip()
        if unit_name.lower() == 'done':
            if len(scores) == 0:
                print("Error: You must enter at least one unit and score.")
                continue
            break
        if not unit_name:
            print("Error: Unit name cannot be empty.")
            continue
            
        score = get_valid_score(unit_name)
            
        units.append(unit_name)
        scores.append(score)

    avg, grade, risk = compute_metrics(scores)

    records[student_id] = {
        "Name": name,
        "Units": units,
        "Scores": scores,
        "Average": avg,
        "Grade": grade,
        "Risk_Level": risk
    }
    
    print(f"\nSuccess! {name} registered.")
    print(f"Average: {avg} | Grade: {grade} | Risk: {risk}")

def view_records(records):
    if not records:
        print("\nNo students registered yet.")
        return
        
    print("\nRegistered Students")
    for student_id, data in records.items():
        print(f"ID: {student_id} | Name: {data['Name']} | Avg: {data['Average']} | Grade: {data['Grade']} | Risk: {data['Risk_Level']}")
   

def display_menu():
    system_records = {}
    
    while True:
        print("\nStudent Academic Monitoring and Support System (SAMSS)")
        print("1. Register a New Student")
        print("2. View All Students")
        print("3. Save Records to File")  
        print("4. Exit System")           
        
        choice = input("Select an option (1-4): ").strip()
        
        if choice == '1':
            register_student(system_records)
        elif choice == '2':
            view_records(system_records)
        elif choice == '3':
            save_records_to_file(system_records)  
        elif choice == '4':
            print("Auto-saving before exit...")
            save_records_to_file(system_records) 
            print("Exiting SAMSS. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


def save_records_to_file(records):
    if not records:
        print("\nError: There are no student records to save right now.")
        return

    try:
        with open("samss_student_records.txt", "w") as file:
            file.write("SAMSS Student Academic Report\n")
            file.write("=====================================\n\n")
            
            for student_id, data in records.items():
                file.write(f"Student ID : {student_id}\n")
                file.write(f"Name       : {data['Name']}\n")
                file.write(f"Average    : {data['Average']}\n")
                file.write(f"Grade      : {data['Grade']}\n")
                file.write(f"Risk Level : {data['Risk_Level']}\n")
                
                file.write("Unit Breakdown:\n")
                for i in range(len(data['Units'])):
                    unit = data['Units'][i]
                    score = data['Scores'][i]
                    file.write(f"  - {unit}: {score}\n")
                
                file.write("-" * 25 + "\n\n")
                
        print("\nSuccess! All student records have been organized and saved to 'samss_student_records.txt'.")
        
    except Exception as e:
        print(f"\nAn error occurred while trying to save the file: {e}")

if __name__ == "__main__":
    display_menu()