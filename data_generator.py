import pandas as pd
# pyrefly: ignore [missing-import]
import numpy as np
import os

def generate_sample_data(file_path="student_scores.csv", num_students=50):
    """
    Generates a realistic student performance CSV dataset with some missing values.
    """
    # Set seed for reproducibility
    np.random.seed(42)
    
    first_names = [
        "Emma", "Liam", "Olivia", "Noah", "Ava", "Oliver", "Sophia", "Elijah", "Isabella", "James",
        "Mia", "Benjamin", "Charlotte", "Lucas", "Amelia", "Alexander", "Harper", "Mason", "Evelyn", "Michael",
        "Abigail", "Ethan", "Emily", "Daniel", "Elizabeth", "Jacob", "Sofia", "Logan", "Avery", "Jackson",
        "Ella", "Levi", "Madison", "Sebastian", "Scarlett", "Mateo", "Victoria", "Jack", "Aria", "Owen"
    ]
                   
    last_names = [
        "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
        "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin",
        "Lee", "Perez", "Thompson", "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson"
    ]
                  
    names = []
    for _ in range(num_students):
        fname = np.random.choice(first_names)
        lname = np.random.choice(last_names)
        names.append(f"{fname} {lname}")
        
    student_ids = [1000 + i for i in range(num_students)]
    
    # Generate scores with a realistic normal distribution around different means for different subjects
    subject_profiles = {
        "Math": (72, 14),
        "Science": (75, 12),
        "English": (78, 10),
        "History": (70, 14),
        "Computer_Science": (82, 13)
    }
    
    data = {
        "Student_ID": student_ids,
        "Name": names
    }
    
    for subject, (mean, std) in subject_profiles.items():
        scores = np.random.normal(mean, std, num_students)
        # Clip scores between 0 and 100, round to integers
        scores = np.clip(scores, 0, 100).round().astype(int)
        
        # Introduce some missing values (~6% chance)
        mask = np.random.rand(num_students) < 0.06
        scores_float = scores.astype(float)
        scores_float[mask] = np.nan
        data[subject] = scores_float
        
    df = pd.DataFrame(data)
    
    # Ensure there's at least a few NaN values to demonstrate cleaning
    if df.isna().sum().sum() == 0:
        df.loc[5, "Math"] = np.nan
        df.loc[12, "Science"] = np.nan
        
    df.to_csv(file_path, index=False)
    print(f"Sample data generated and saved to '{file_path}' ({num_students} students).")

if __name__ == "__main__":
    generate_sample_data()
