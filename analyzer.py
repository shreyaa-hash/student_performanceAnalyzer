import os
import pandas as pd
# pyrefly: ignore [missing-import]
import numpy as np
# pyrefly: ignore [missing-import]
import matplotlib
# Use Agg backend for non-interactive plot generation (so it works headless/server-side too)
matplotlib.use('Agg')
# pyrefly: ignore [missing-import]
import matplotlib.pyplot as plt

class StudentPerformanceAnalyzer:
    def __init__(self, file_path):
        self.file_path = file_path
        self.raw_df = None
        self.df = None
        self.subjects = []
        self.imputation_log = []
        
        self._load_and_clean_data()

    def _load_and_clean_data(self):
        """Loads CSV data and cleans missing values by imputing them with the subject mean."""
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"The file {self.file_path} does not exist.")
            
        # Read the CSV file
        self.raw_df = pd.read_csv(self.file_path)
        self.df = self.raw_df.copy()
        
        # Verify basic columns exist
        if 'Name' not in self.df.columns:
            # If Name isn't present, check if there's any text column we can use as Name
            text_cols = self.df.select_dtypes(include=['object']).columns
            if len(text_cols) > 0:
                self.df.rename(columns={text_cols[0]: 'Name'}, inplace=True)
            else:
                # Fallback: create placeholder names
                self.df['Name'] = [f"Student {i+1}" for i in range(len(self.df))]
                
        if 'Student_ID' not in self.df.columns:
            self.df['Student_ID'] = range(1001, 1001 + len(self.df))
            
        # Identify subject columns: numeric columns excluding ID and Name
        exclude_cols = ['student_id', 'id', 'name']
        self.subjects = [
            col for col in self.df.select_dtypes(include=[np.number]).columns
            if col.lower() not in exclude_cols
        ]
        
        if not self.subjects:
            raise ValueError("No numeric subject score columns found in the CSV dataset.")
            
        # Perform cleaning: impute missing values with the subject mean
        for col in self.subjects:
            null_mask = self.df[col].isna()
            if null_mask.any():
                subject_mean = round(self.df[col].mean(), 1)
                # If all are NaN, mean is NaN, default to 50
                if pd.isna(subject_mean):
                    subject_mean = 50.0
                
                # Log the imputation for reporting
                for idx, row in self.df[null_mask].iterrows():
                    student_name = row['Name']
                    self.imputation_log.append({
                        'Student_ID': row['Student_ID'],
                        'Name': student_name,
                        'Subject': col,
                        'Imputed_Value': subject_mean
                    })
                    
                # Impute values
                self.df.loc[null_mask, col] = subject_mean
                
        # Calculate calculated fields: Total Score and Average Score per student
        self.df['Total_Score'] = self.df[self.subjects].sum(axis=1)
        self.df['Average_Score'] = round(self.df[self.subjects].mean(axis=1), 2)
        
    def get_overall_summary(self, passing_score=40):
        """Returns overall class summary metrics."""
        total_students = len(self.df)
        if total_students == 0:
            return {}
            
        class_avg = round(self.df['Average_Score'].mean(), 2)
        highest_avg = self.df['Average_Score'].max()
        lowest_avg = self.df['Average_Score'].min()
        
        # Calculate passing status (student passes if their average score is >= passing_score)
        passed_count = (self.df['Average_Score'] >= passing_score).sum()
        pass_percentage = round((passed_count / total_students) * 100, 2)
        
        # Subject with highest class average
        subj_means = {subj: self.df[subj].mean() for subj in self.subjects}
        best_subject = max(subj_means, key=subj_means.get)
        toughest_subject = min(subj_means, key=subj_means.get)
        
        return {
            'total_students': total_students,
            'class_average': class_avg,
            'highest_average': highest_avg,
            'lowest_average': lowest_avg,
            'pass_percentage': pass_percentage,
            'best_subject': best_subject,
            'toughest_subject': toughest_subject,
            'imputed_count': len(self.imputation_log)
        }
        
    def get_subject_statistics(self):
        """Returns statistical breakdown for each subject using pandas & numpy."""
        stats = []
        for subj in self.subjects:
            scores = self.df[subj].values
            stats.append({
                'Subject': subj,
                'Mean': round(np.mean(scores), 2),
                'Median': round(np.median(scores), 2),
                'Highest': round(np.max(scores), 2),
                'Lowest': round(np.min(scores), 2),
                'Std_Dev': round(np.std(scores), 2)
            })
        return pd.DataFrame(stats)
        
    def get_top_performers(self, top_n=5):
        """Returns the top N performing students based on average score."""
        columns_to_show = ['Student_ID', 'Name'] + self.subjects + ['Total_Score', 'Average_Score']
        top_students = self.df.sort_values(by='Average_Score', ascending=False).head(top_n)
        return top_students[columns_to_show]
        
    def get_struggling_students(self, passing_score=40):
        """Returns list of students who have an average score below passing_score or fail individual subjects."""
        # Students who fail overall average
        overall_fails = self.df[self.df['Average_Score'] < passing_score]
        
        # Students failing one or more subjects
        subject_fails = []
        for _, row in self.df.iterrows():
            failed_subjs = [subj for subj in self.subjects if row[subj] < passing_score]
            if failed_subjs:
                subject_fails.append({
                    'Student_ID': row['Student_ID'],
                    'Name': row['Name'],
                    'Average': row['Average_Score'],
                    'Failed_Subjects': ", ".join(failed_subjs),
                    'Count': len(failed_subjs)
                })
        return pd.DataFrame(subject_fails)

    def get_subject_comparison_fig(self):
        """Generates and returns the subject-wise performance bar chart."""
        primary_color = '#4A69BD'
        background_color = '#F8F9FA'
        grid_color = '#E1E8ED'
        
        fig, ax = plt.subplots(figsize=(9, 5.5))
        fig.patch.set_facecolor(background_color)
        ax.set_facecolor('white')
        
        subj_stats = self.get_subject_statistics()
        bars = ax.bar(subj_stats['Subject'], subj_stats['Mean'], color=primary_color, edgecolor='none', width=0.6, alpha=0.9)
        ax.set_title('Subject-wise Performance (Average Score)', fontsize=14, fontweight='bold', pad=15, color='#2C3E50')
        ax.set_ylabel('Average Score', fontsize=11, labelpad=10)
        ax.set_xlabel('Subjects', fontsize=11, labelpad=10)
        ax.set_ylim(0, 105)
        ax.grid(axis='y', linestyle='--', alpha=0.7, color=grid_color)
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2.0, height + 1.5, f'{height:.1f}', ha='center', va='bottom', fontsize=9, fontweight='semibold')
            
        fig.tight_layout()
        return fig
        
    def get_score_distribution_fig(self):
        """Generates and returns the box plot score distribution by subject."""
        primary_color = '#4A69BD'
        secondary_color = '#079992'
        accent_color = '#E55039'
        background_color = '#F8F9FA'
        grid_color = '#E1E8ED'
        
        fig, ax = plt.subplots(figsize=(9, 5.5))
        fig.patch.set_facecolor(background_color)
        ax.set_facecolor('white')
        
        box_data = [self.df[subj].values for subj in self.subjects]
        
        box = ax.boxplot(box_data, labels=self.subjects, patch_artist=True, 
                          boxprops=dict(facecolor=primary_color, color='#2C3E50', alpha=0.7),
                          capprops=dict(color='#2C3E50', linewidth=1.5),
                          whiskerprops=dict(color='#2C3E50', linewidth=1.5),
                          flierprops=dict(marker='o', markerfacecolor=accent_color, markeredgecolor='none', markersize=6),
                          medianprops=dict(color=accent_color, linewidth=2))
                          
        colors = [primary_color, secondary_color, '#78E08F', '#F6B93B', '#60A3BC']
        for patch, color in zip(box['boxes'], colors * (len(self.subjects) // len(colors) + 1)):
            patch.set_facecolor(color)
            
        ax.set_title('Score Spread and Outliers by Subject', fontsize=14, fontweight='bold', pad=15, color='#2C3E50')
        ax.set_ylabel('Score Range', fontsize=11, labelpad=10)
        ax.set_xlabel('Subjects', fontsize=11, labelpad=10)
        ax.set_ylim(0, 105)
        ax.grid(axis='y', linestyle='--', alpha=0.7, color=grid_color)
        fig.tight_layout()
        return fig
        
    def get_performance_spread_fig(self):
        """Generates and returns the histogram of overall average scores."""
        secondary_color = '#079992'
        accent_color = '#E55039'
        background_color = '#F8F9FA'
        grid_color = '#E1E8ED'
        
        fig, ax = plt.subplots(figsize=(9, 5.5))
        fig.patch.set_facecolor(background_color)
        ax.set_facecolor('white')
        
        ax.hist(self.df['Average_Score'], bins=10, color=secondary_color, edgecolor='white', alpha=0.85, density=False)
        ax.set_title('Overall Student Performance Spread', fontsize=14, fontweight='bold', pad=15, color='#2C3E50')
        ax.set_xlabel('Average Score Ranges', fontsize=11, labelpad=10)
        ax.set_ylabel('Number of Students', fontsize=11, labelpad=10)
        ax.grid(axis='y', linestyle='--', alpha=0.7, color=grid_color)
        
        class_avg = self.df['Average_Score'].mean()
        ax.axvline(class_avg, color=accent_color, linestyle='--', linewidth=2, label=f'Class Average ({class_avg:.1f})')
        ax.legend(loc='upper left', framealpha=0.9)
        fig.tight_layout()
        return fig
        
    def get_top_performers_fig(self):
        """Generates and returns a horizontal bar chart of top 5 students."""
        background_color = '#F8F9FA'
        grid_color = '#E1E8ED'
        
        fig, ax = plt.subplots(figsize=(10, 6))
        fig.patch.set_facecolor(background_color)
        ax.set_facecolor('white')
        
        top_performers = self.df.sort_values(by='Average_Score', ascending=True).tail(5)
        
        y_pos = np.arange(len(top_performers))
        left_val = np.zeros(len(top_performers))
        
        colors = ['#1E3799', '#3C6382', '#0A3D62', '#079992', '#38ADA9']
        for i, subj in enumerate(self.subjects):
            subj_scores = top_performers[subj].values
            color = colors[i % len(colors)]
            ax.barh(y_pos, subj_scores, left=left_val, label=subj, color=color, alpha=0.85, height=0.5)
            left_val += subj_scores
            
        ax.set_yticks(y_pos)
        ax.set_yticklabels(top_performers['Name'], fontsize=11, fontweight='semibold')
        ax.set_title('Top 5 Performers & Subject Contributions', fontsize=14, fontweight='bold', pad=15, color='#2C3E50')
        ax.set_xlabel('Cumulative Score Breakdown', fontsize=11, labelpad=10)
        
        ax.legend(loc='lower right', bbox_to_anchor=(1.0, 0.0), ncol=len(self.subjects), framealpha=0.9)
        ax.grid(axis='x', linestyle='--', alpha=0.7, color=grid_color)
        fig.tight_layout()
        return fig

    def generate_plots(self, output_dir='plots'):
        """Generates visual representation graphs for student score distributions and saves them to disk."""
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        generated_files = []
        background_color = '#F8F9FA'
        
        # 1. Subject comparison chart (Bar Chart)
        fig1 = self.get_subject_comparison_fig()
        bar_path = os.path.join(output_dir, 'subject_comparison.png')
        fig1.savefig(bar_path, dpi=150, facecolor=background_color)
        plt.close(fig1)
        generated_files.append(bar_path)
        
        # 2. Score Distribution (Box Plot)
        fig2 = self.get_score_distribution_fig()
        box_path = os.path.join(output_dir, 'score_distribution.png')
        fig2.savefig(box_path, dpi=150, facecolor=background_color)
        plt.close(fig2)
        generated_files.append(box_path)
        
        # 3. Performance Spread (Histogram)
        fig3 = self.get_performance_spread_fig()
        hist_path = os.path.join(output_dir, 'performance_spread.png')
        fig3.savefig(hist_path, dpi=150, facecolor=background_color)
        plt.close(fig3)
        generated_files.append(hist_path)
        
        # 4. Top Performers Breakdown (Horizontal stacked bar chart)
        fig4 = self.get_top_performers_fig()
        top_path = os.path.join(output_dir, 'top_performers.png')
        fig4.savefig(top_path, dpi=150, facecolor=background_color)
        plt.close(fig4)
        generated_files.append(top_path)
        
        return generated_files

    def export_report_markdown(self, output_file='performance_report.md', passing_score=40):
        """Generates a complete markdown report containing all statistics and analysis."""
        summary = self.get_overall_summary(passing_score)
        subj_stats = self.get_subject_statistics()
        top_performers = self.get_top_performers(5)
        strugglers = self.get_struggling_students(passing_score)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"# Student Performance Analysis Report\n\n")
            f.write(f"**Source File:** `{os.path.basename(self.file_path)}`  \n")
            f.write(f"**Generated On:** {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}  \n\n")
            
            f.write(f"## 1. Class Overview Summary\n\n")
            f.write(f"| Metric | Value |\n")
            f.write(f"| :--- | :--- |\n")
            f.write(f"| Total Students | {summary.get('total_students')} |\n")
            f.write(f"| Class Average Score | {summary.get('class_average')}% |\n")
            f.write(f"| Highest Average Score | {summary.get('highest_average')}% |\n")
            f.write(f"| Lowest Average Score | {summary.get('lowest_average')}% |\n")
            f.write(f"| Passing Percentage (Average >= {passing_score}%) | {summary.get('pass_percentage')}% |\n")
            f.write(f"| Best Performing Subject | {summary.get('best_subject')} |\n")
            f.write(f"| Toughest Subject (Lowest Average) | {summary.get('toughest_subject')} |\n")
            f.write(f"| Data Imputation Actions (Missing Scores Filled) | {summary.get('imputed_count')} |\n\n")
            
            if len(self.imputation_log) > 0:
                f.write(f"### Data Cleaning Log (Imputed Missing Values)\n")
                f.write(f"The following missing scores were imputed with the subject's mean score to prevent skewing general performance statistics:\n\n")
                f.write(f"| Student ID | Name | Subject | Filled Value |\n")
                f.write(f"| :--- | :--- | :--- | :--- |\n")
                for entry in self.imputation_log:
                    f.write(f"| {entry['Student_ID']} | {entry['Name']} | {entry['Subject']} | {entry['Imputed_Value']} |\n")
                f.write(f"\n")
                
            f.write(f"## 2. Subject Performance Metrics\n\n")
            f.write(subj_stats.to_markdown(index=False))
            f.write(f"\n\n")
            
            f.write(f"## 3. Top 5 Performers\n\n")
            f.write(top_performers.to_markdown(index=False))
            f.write(f"\n\n")
            
            f.write(f"## 4. Academic Support Recommendations (Failing Students)\n\n")
            if len(strugglers) == 0:
                f.write(f"All students passed the minimum score criteria of {passing_score}% in all subjects. No academic support needed at this time.\n")
            else:
                f.write(f"The following students scored below {passing_score}% in one or more subjects and require academic intervention:\n\n")
                f.write(strugglers.to_markdown(index=False))
                f.write(f"\n")
                
            f.write(f"\n## 5. Visualizations Saved\n")
            f.write(f"Four visualizations have been generated in the `plots/` directory:\n")
            f.write(f"- `plots/subject_comparison.png` - Average subject scores comparison\n")
            f.write(f"- `plots/score_distribution.png` - Box plot showing distributions and outliers\n")
            f.write(f"- `plots/performance_spread.png` - Class score density and distribution\n")
            f.write(f"- `plots/top_performers.png` - Horizontal stacked bars showing top achievers\n")
            
        return output_file
