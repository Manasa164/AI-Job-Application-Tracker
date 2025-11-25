import json
import os
from datetime import datetime

# Optional: for email notifications
# import smtplib
# from email.message import EmailMessage

# File to store job data
DATA_FILE = "job_applications.json"

# Load existing job data
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return {}

# Save job data to JSON
def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

# Add a new job application
def add_job(data):
    company = input("Enter company name: ").strip()
    role = input("Enter role: ").strip()
    status = input("Enter status (Applied/Interviewed/Offer/Rejected): ").strip()
    deadline = input("Enter application deadline (YYYY-MM-DD): ").strip()

    job_id = str(len(data) + 1)
    data[job_id] = {
        "company": company,
        "role": role,
        "status": status,
        "deadline": deadline
    }
    save_data(data)
    print(f"\n✅ Job added successfully with ID: {job_id}\n")

# Update job status
def update_job(data):
    job_id = input("Enter Job ID to update: ").strip()
    if job_id in data:
        new_status = input("Enter new status: ").strip()
        data[job_id]["status"] = new_status
        save_data(data)
        print(f"\n✅ Job ID {job_id} updated successfully.\n")
    else:
        print("\n❌ Job ID not found.\n")

# Delete a job
def delete_job(data):
    job_id = input("Enter Job ID to delete: ").strip()
    if job_id in data:
        del data[job_id]
        save_data(data)
        print(f"\n✅ Job ID {job_id} deleted successfully.\n")
    else:
        print("\n❌ Job ID not found.\n")

# Display all jobs
def view_jobs(data):
    if not data:
        print("\n⚠️ No job applications found.\n")
        return
    print("\n--- Job Applications ---")
    for job_id, job in data.items():
        print(f"ID: {job_id} | Company: {job['company']} | Role: {job['role']} | Status: {job['status']} | Deadline: {job['deadline']}")
    print("------------------------\n")

# Generate summary
def summary(data):
    if not data:
        print("\n⚠️ No job applications to summarize.\n")
        return
    total = len(data)
    status_count = {}
    for job in data.values():
        status_count[job['status']] = status_count.get(job['status'], 0) + 1
    print("\n--- Summary ---")
    print(f"Total Applications: {total}")
    for status, count in status_count.items():
        print(f"{status}: {count}")
    print("----------------\n")

# Optional: Send email reminder
# def send_email_reminder(job):
#     email_address = "your_email@example.com"
#     email_password = "your_password"
#     msg = EmailMessage()
#     msg['Subject'] = f"Reminder: {job['role']} at {job['company']} Deadline"
#     msg['From'] = email_address
#     msg['To'] = "recipient_email@example.com"
#     msg.set_content(f"Reminder: Your application for {job['role']} at {job['company']} is due on {job['deadline']}.")
#     with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
#         smtp.login(email_address, email_password)
#         smtp.send_message(msg)

# Main menu
def main():
    data = load_data()
    while True:
        print("===== AI-Powered Job Application Tracker =====")
        print("1. Add Job Application")
        print("2. Update Job Status")
        print("3. Delete Job Application")
        print("4. View All Applications")
        print("5. Generate Summary")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_job(data)
        elif choice == "2":
            update_job(data)
        elif choice == "3":
            delete_job(data)
        elif choice == "4":
            view_jobs(data)
        elif choice == "5":
            summary(data)
        elif choice == "6":
            print("\n👋 Exiting Job Tracker. Goodbye!\n")
            break
        else:
            print("\n❌ Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main()
