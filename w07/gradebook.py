import csv
import numpy as np

# Grading scheme weights
WEIGHTS = {
    "HW": 0.20,     # Homework (number of homework taken: HW1, HW2)
    "Quiz": 0.30,   # Quizzes (number of quizzes taken: Quiz1, Quiz2)
    "Exam": 0.50    # Exams (number of exams taken: Exam1, Exam2)
}
SCORES_PER_CATEGORY = {
    "HW": 2,
    "Quiz": 2,
    "Exam": 2
}
SCORES_FILE = "student_scores.csv"

def get_letter_grade(score):
    """
    Converts a percentage score into a letter grade.
    """
    if score >= 93:
        return 'A'
    elif score >= 90:
        return 'A-'
    elif score >= 87:
        return 'B+'
    elif score >= 83:
        return 'B'
    elif score >= 80:
        return 'B-'
    elif score >= 77:
        return 'C+'
    elif score >= 73:
        return 'C'
    elif score >= 70:
        return 'C-'
    elif score >= 60:
        return 'D'
    else:
        return 'F'


def calculate_weighted_score(student_scores):
    """
    Calculates the final weighted percentage score for a single student.
    """
    final_score = 0.0
    score_index = 0
    
    # Iterate through each category (HW, Quiz, Exam)
    for category, weight in WEIGHTS.items():
        num_scores = SCORES_PER_CATEGORY[category]
        
        # Extract the scores for the current category
        category_scores = student_scores[score_index : score_index + num_scores]
        
        # Calculate the average score for this category
        if category_scores:
            category_avg = sum(category_scores) / len(category_scores)
        else:
            # Handle case where a category is empty
            category_avg = 0 
            
        # Add the weighted average to the final score
        final_score += category_avg * weight
        
        # Move the index to the start of the next category's scores
        score_index += num_scores

    return final_score


def read_scores_data(filename):
    """
    Reads student scores from a CSV file into a dictionary.
    """
    student_data = {}
    
    try:
        with open(filename, 'r', newline='') as csvfile:
            reader = csv.reader(csvfile)
            header = next(reader) # Read the header row
            
            # Determine score column indices (assuming ID and Name are first two columns)
            score_indices = list(range(2, len(header))) 

            for row in reader:
                if len(row) > 1:
                    student_id = row[0]
                    name = row[1]
                    
                    scores = []
                    # Extract and convert score columns to float
                    for i in score_indices:
                        try:
                            scores.append(float(row[i]))
                        except ValueError:
                            print(f"Warning: Non-numeric score found for {name} in column {header[i]}. Skipping.")
                            # For robust calculation, we'll stop processing this student's scores if one is bad
                            scores = None
                            break
                    
                    if scores is not None:
                        # Store data: [Name, [Score1, Score2, ...]]
                        student_data[student_id] = [name, scores]

    except FileNotFoundError:
        print(f"ERROR: The file '{filename}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred during file reading: {e}")

    return student_data


def generate_class_report(calculated_data):
    """
    Generates a formatted report showing individual student results and class statistics.
    """
    if not calculated_data:
        print("\n--- REPORT ERROR ---")
        print("No student data available to generate a report.")
        return

    # Prepare for class statistics calculation
    all_final_scores = []

    # --- Print Header and Table ---
    print("\n" + "="*80)
    print(f"{'Student ID':<12}{'Student Name':<20}{'Final Score (%)':>15}{'Letter Grade':>15}")
    print("-" * 80)

    for student_id, (name, final_score) in calculated_data.items():
        letter_grade = get_letter_grade(final_score)
        
        # Add score for class statistics
        all_final_scores.append(final_score)

        print(f"{student_id:<12}{name:<20}{final_score:>15.2f}{letter_grade:>15}")

    print("="*80)

    # --- Print Class Statistics ---
    final_scores_array = np.array(all_final_scores)

    class_avg = np.mean(final_scores_array)
    class_median = np.median(final_scores_array)
    class_stdev = np.std(final_scores_array)
    
    print("\n--- CLASS PERFORMANCE SUMMARY ---")
    print(f"Total Students Processed: {len(calculated_data)}")
    print(f"Class Average Score: {class_avg:.2f}% ({get_letter_grade(class_avg)})")
    print(f"Class Median Score: {class_median:.2f}%")
    print(f"Standard Deviation: {class_stdev:.2f}")
    print("-----------------------------------")


def main():
    """
    Manage the data loading, calculation, and reporting process.
    """
    print("\n--- Student Gradebook and Performance Reporter ---")
    print("Welcome! Processing student scores using the following weights:")
    for cat, w in WEIGHTS.items():
        print(f"  {cat}: {w*100:.0f}%")
    print("-" * 50)
    
    # 1. Read the scores data
    # student_data structure: {ID: [Name, [scores...]]}
    student_data = read_scores_data(SCORES_FILE)

    if not student_data:
        return # Exit if file reading failed

    # Dictionary to store final calculated results
    final_results = {}
    
    # 2. Process each student
    for student_id, data in student_data.items():
        name, scores = data
        
        try:
            final_percentage = calculate_weighted_score(scores)
            final_results[student_id] = [name, final_percentage]
        except Exception as e:
            print(f"Calculation Error for {name} ({student_id}): {e}. Skipping.")
            
    # 3. Generate the final report
    generate_class_report(final_results)

if __name__ == "__main__":
    main()