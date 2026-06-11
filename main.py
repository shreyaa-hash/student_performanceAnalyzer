import os
import sys
from tabulate import tabulate

# Add current directory to path just in case
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data_generator import generate_sample_data
from analyzer import StudentPerformanceAnalyzer

# ANSI Color Codes for beautiful terminal output
HEADER = '\033[95m'
BLUE = '\033[94m'
CYAN = '\033[96m'
GREEN = '\033[92m'
WARNING = '\033[93m'
FAIL = '\033[91m'
ENDC = '\033[0m'
BOLD = '\033[1m'
UNDERLINE = '\033[4m'

def clean_terminal():
    """Clears the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(title):
    """Prints a styled header."""
    print(f"\n{BOLD}{CYAN}{'='*60}{ENDC}")
    print(f"{BOLD}{BLUE} {title.center(58)} {ENDC}")
    print(f"{BOLD}{CYAN}{'='*60}{ENDC}\n")

def print_message(message, category="info"):
    """Prints helper message with colors."""
    if category == "success":
        print(f"{GREEN}[✓] {message}{ENDC}")
    elif category == "warning":
        print(f"{WARNING}[!] {message}{ENDC}")
    elif category == "error":
        print(f"{FAIL}[✗] {message}{ENDC}")
    else:
        print(f"{BLUE}[•] {message}{ENDC}")

def get_input(prompt, default=None):
    """Utility to prompt the user with a default option."""
    prompt_str = f"{BOLD}{prompt}{ENDC}"
    if default is not None:
        prompt_str += f" [{default}]"
    prompt_str += ": "
    
    try:
        val = input(prompt_str).strip()
        if not val and default is not None:
            return default
        return val
    except (KeyboardInterrupt, EOFError):
        print("\nExiting...")
        sys.exit(0)

class StudentPerformanceCLI:
    def __init__(self):
        self.analyzer = None
        self.file_path = "student_scores.csv"
        self.passing_score = 40
        
    def run(self):
        clean_terminal()
        print_header("STUDENT PERFORMANCE ANALYZER")
        
        # Check if CSV exists, if not, ask to generate
        if not os.path.exists(self.file_path):
            print_message(f"Data file '{self.file_path}' not found in the current directory.", "warning")
            choice = get_input("Would you like to generate a sample student dataset? (y/n)", "y").lower()
            if choice == 'y':
                try:
                    num_students = int(get_input("How many students should the dataset contain?", "50"))
                    generate_sample_data(self.file_path, num_students)
                    print_message("Sample data generated successfully!", "success")
                except ValueError:
                    print_message("Invalid number. Generating sample dataset with 50 students.", "warning")
                    generate_sample_data(self.file_path, 50)
            else:
                self.file_path = get_input("Please enter the path to your student marks CSV file")
                
        # Attempt to load data
        self.load_analyzer()
        
        while True:
            self.display_menu()
            choice = get_input("Select an option (1-7)", "1")
            
            if choice == '1':
                # Reload or load a new CSV
                path = get_input("Enter CSV path to load", self.file_path)
                if os.path.exists(path):
                    self.file_path = path
                    self.load_analyzer()
                else:
                    print_message(f"File '{path}' does not exist.", "error")
                    
            elif choice == '2':
                self.show_class_overview()
                
            elif choice == '3':
                self.show_subject_statistics()
                
            elif choice == '4':
                self.export_report()
                
            elif choice == '5':
                self.generate_and_view_plots()
                
            elif choice == '6':
                self.regenerate_mock_data()
                
            elif choice == '7':
                print_header("THANK YOU FOR USING PERFORMANCE ANALYZER")
                break
            else:
                print_message("Invalid choice. Please select between 1 and 7.", "error")
            
            get_input("\nPress Enter to return to the menu")
            clean_terminal()

    def load_analyzer(self):
        """Attempts to load/initialize the analyzer object."""
        try:
            print_message(f"Loading and processing data from '{self.file_path}'...")
            self.analyzer = StudentPerformanceAnalyzer(self.file_path)
            print_message("Data successfully loaded and cleaned!", "success")
            
            # Show any imputations that took place
            if self.analyzer.imputation_log:
                print_message(f"Detected {len(self.analyzer.imputation_log)} missing score(s) which were auto-imputed.", "warning")
        except Exception as e:
            print_message(f"Failed to load dataset: {e}", "error")
            self.analyzer = None

    def display_menu(self):
        """Displays main interaction dashboard."""
        print_header("ANALYSIS DASHBOARD")
        print(f"Current File: {BOLD}{self.file_path}{ENDC}")
        print(f"Loaded Status: {GREEN}LOADED{ENDC}" if self.analyzer else f"Loaded Status: {FAIL}NOT LOADED{ENDC}")
        print(f"Passing Score Threshold: {BOLD}{self.passing_score}%{ENDC}\n")
        
        print(f" {BOLD}1.{ENDC} Load / Switch Student CSV File")
        print(f" {BOLD}2.{ENDC} View Class Overview & Top Performers")
        print(f" {BOLD}3.{ENDC} View Subject-wise Detailed Statistics")
        print(f" {BOLD}4.{ENDC} Export Complete Markdown/Text Performance Report")
        print(f" {BOLD}5.{ENDC} Generate & Save Visualization Plots")
        print(f" {BOLD}6.{ENDC} Generate New Mock Student CSV")
        print(f" {BOLD}7.{ENDC} Exit")
        print(f"{CYAN}{'-'*60}{ENDC}\n")

    def show_class_overview(self):
        """Displays overview stats and top performing students."""
        if not self.analyzer:
            print_message("No student dataset loaded. Please load a valid file first.", "error")
            return
            
        summary = self.analyzer.get_overall_summary(self.passing_score)
        
        print_header("CLASS SUMMARY OVERVIEW")
        overview_data = [
            ["Total Students Analyzed", summary['total_students']],
            ["Overall Class Average Score", f"{summary['class_average']}%"],
            ["Highest Average Score achieved", f"{summary['highest_average']}%"],
            ["Lowest Average Score achieved", f"{summary['lowest_average']}%"],
            [f"Passing Percentage (Average >= {self.passing_score}%)", f"{summary['pass_percentage']}%"],
            ["Best Performing Subject", summary['best_subject']],
            ["Toughest Subject (Lowest Average)", summary['toughest_subject']],
            ["Imputed Missing Value Count", summary['imputed_count']]
        ]
        print(tabulate(overview_data, headers=["Metric", "Value"], tablefmt="fancy_grid"))
        
        print(f"\n{BOLD}{GREEN}★ TOP 5 PERFORMING STUDENTS ★{ENDC}")
        top_df = self.analyzer.get_top_performers(5)
        print(tabulate(top_df, headers="keys", showindex=False, tablefmt="fancy_grid"))

    def show_subject_statistics(self):
        """Displays statistics for individual subjects."""
        if not self.analyzer:
            print_message("No student dataset loaded. Please load a valid file first.", "error")
            return
            
        print_header("SUBJECT-WISE PERFORMANCE METRICS")
        stats_df = self.analyzer.get_subject_statistics()
        print(tabulate(stats_df, headers="keys", showindex=False, tablefmt="fancy_grid"))
        
        # Display academic support recommendations if any exist
        print(f"\n{BOLD}{WARNING}▲ ACADEMIC SUPPORT RECOMMENDATIONS (STUDENTS SCORING < {self.passing_score}%) ▲{ENDC}")
        strugglers = self.analyzer.get_struggling_students(self.passing_score)
        if len(strugglers) == 0:
            print_message(f"Awesome! All students scored >= {self.passing_score}% across all subjects.", "success")
        else:
            print(tabulate(strugglers, headers="keys", showindex=False, tablefmt="fancy_grid"))

    def export_report(self):
        """Exports statistical summary report to a markdown file."""
        if not self.analyzer:
            print_message("No student dataset loaded. Please load a valid file first.", "error")
            return
            
        out_name = f"performance_report_{os.path.splitext(os.path.basename(self.file_path))[0]}.md"
        out_path = get_input("Enter report file name to save", out_name)
        
        try:
            saved_file = self.analyzer.export_report_markdown(out_path, self.passing_score)
            print_message(f"Report successfully saved to '{os.path.abspath(saved_file)}'", "success")
        except Exception as e:
            print_message(f"Error saving report: {e}", "error")

    def generate_and_view_plots(self):
        """Generates plots and displays confirmation details."""
        if not self.analyzer:
            print_message("No student dataset loaded. Please load a valid file first.", "error")
            return
            
        plot_dir = get_input("Enter directory name to save visualizations", "plots")
        try:
            print_message("Generating charts using Matplotlib...")
            saved_files = self.analyzer.generate_plots(plot_dir)
            print_message(f"Generated {len(saved_files)} charts successfully in '{os.path.abspath(plot_dir)}':", "success")
            for sf in saved_files:
                print(f"  - {BOLD}{os.path.basename(sf)}{ENDC}")
        except Exception as e:
            print_message(f"Error generating plots: {e}", "error")

    def regenerate_mock_data(self):
        """Allows generating a new sample student dataset from the menu."""
        file_path = get_input("Enter file name for the new mock dataset", "student_scores.csv")
        try:
            num_students = int(get_input("Enter student count", "50"))
            generate_sample_data(file_path, num_students)
            print_message(f"New dataset generated: '{file_path}'", "success")
            
            # Offer to load it immediately
            load_now = get_input("Would you like to load this new dataset now? (y/n)", "y").lower()
            if load_now == 'y':
                self.file_path = file_path
                self.load_analyzer()
        except ValueError:
            print_message("Invalid number entered. Operation cancelled.", "error")
        except Exception as e:
            print_message(f"Error generating dataset: {e}", "error")

if __name__ == "__main__":
    cli = StudentPerformanceCLI()
    cli.run()
