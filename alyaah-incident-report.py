def check_status_validity(status):
    allowed_statuses = ["For Review", "On Progress", "Completed", "Rejected", "Needs Revision"]
    if status in allowed_statuses:
        return True
    return False

def print_report(report):
    print("Report ID: " + str(report["id"]))
    print("Reporter Name: " + report["reporter"])
    print("Incident Type: " + report["type"])
    print("Priority: " + report["priority"])
    print("Description: " + report["description"])
    print("Evidence Attached: " + str(report["evidence"]))
    print("Current Status: " + report["status"])

reports = []
next_id = 1

while True:
    print("=== STUDENT INCIDENT REPORT MANAGEMENT SYSTEM ===")
    print("1. Submit a new report")
    print("2. Review all submitted reports")
    print("3. Update report status")
    print("4. Count reports by status")
    print("5. Exit")
    
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        print("=== SUBMIT NEW REPORT ===")
        reporter = input("Enter reporter name: ")
        
        print("Enter incident type (lost id / room issue / lab equipment damage / bullying):")
        inc_type = input()
        
        print("Enter priority (low / medium / high):")
        priority = input()
        
        print("Enter incident description:")
        description = input()
        
        print("Is there evidence attached? (yes/no):")
        evidence_raw = input().strip().lower()
        
        has_evidence = False
        if evidence_raw == "yes":
            has_evidence = True

        if next_id == 1:
            initial_status = "For Review"
        else:
            initial_status = "On Progress"

        new_report = {
            "id": next_id,
            "reporter": reporter,
            "type": inc_type,
            "priority": priority,
            "description": description,
            "evidence": has_evidence,
            "status": initial_status
        }
        
        reports.append(new_report)

        print("Report submitted successfully.")
        print("Assigned Report ID: " + str(next_id))
        print("Current Status: " + initial_status)
        
        next_id = next_id + 1

    elif choice == "2":
        print("=== ALL SUBMITTED REPORTS ===")
        if len(reports) == 0:
            print("No reports submitted yet.")
        else:
            for report in reports:
                print_report(report)

    elif choice == "3":
        print("=== UPDATE REPORT STATUS ===")
        if len(reports) == 0:
            print("No reports submitted yet.")
        else:
            for report in reports:
                print_report(report)

            target_id = int(input("Enter Report ID to update: "))
            
            found_report = None
            for report in reports:
                if report["id"] == target_id:
                    found_report = report
                    break

            if found_report is not None:
                print("Current Status: " + found_report["status"])
                print("Allowed New Status: On Progress, For Review, Completed, Rejected, Needs Revision")
                new_status = input("Enter new status: ")
                
                found_report["status"] = new_status
                print("Status updated successfully.")
                print("New Status: " + new_status)
            else:
                print("Report ID not found.")

    elif choice == "4":
        print("=== REPORT STATUS COUNTS ===")
        for_review_count = 0
        completed_count = 0
        on_progress_count = 0
        
        for report in reports:
            if report["status"] == "For Review":
                for_review_count = for_review_count + 1
            elif report["status"] == "Completed":
                completed_count = completed_count + 1
            elif report["status"] == "On Progress":
                on_progress_count = on_progress_count + 1

        print("For Review: " + str(for_review_count))
        print("Completed: " + str(completed_count))
        print("On Progress: " + str(on_progress_count))

    elif choice == "5":
        print("Exiting program.")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 5.")
