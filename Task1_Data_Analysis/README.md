## Student Data Analysis Using Python

QSkill Python Development Internship – Task 1

 1. About the Project

I developed this project using Python to analyse student data and understand how Python libraries are used in data analysis and visualization.

The program reads student information from a CSV file and performs basic analysis on their marks. It calculates important results and generates graphs to present the data in a clear and understandable way.

 2. Project Objectives

The main objectives of this project are:

- To read student information from a CSV file.
- To calculate the average, highest, and lowest marks.
- To identify the top-performing and lowest-performing students.
- To check the dataset for missing values.
- To represent the data using different types of graphs.

 3. Tools and Technologies Used

- **Python:** Used to develop and execute the program.
- **Pandas:** Used to read, organize, and analyse the student data.
- **Matplotlib:** Used to create bar charts and scatter plots.
- **Seaborn:** Used to create a heatmap for data visualization.

 4. Project Folder Structure

```text
Task1_Data_Analysis/
│
├── main_analysis.py
├── students.csv
├── bar_chart.png
├── scatter_plot.png
├── heatmap.png
└── README.md
```

 5. Dataset Details

For this project, I created a sample dataset containing information about five students. The data is stored in a CSV file named `students.csv`.

The dataset contains the following columns:

- **Name:** Student's name.
- **Marks:** Marks obtained by the student.
- **Age:** Student's age.

 6. Features of the Project

**1. Reading Student Data**

The program uses Pandas to read student details from the `students.csv` file and display them in a structured format.

**2. Analysing Student Marks**

It calculates the average, highest, and lowest marks to understand the overall performance of the students.

**3. Identifying Student Performance**

The program identifies the student who scored the highest marks and the student who scored the lowest marks.

**4. Checking Missing Values**

It checks the dataset for missing values to make sure the available data is complete.

**5. Data Visualization**

The program generates three graphs to make the analysis easier to understand:

- **Bar Chart:** Compares the marks obtained by different students.
- **Scatter Plot:** Shows the relationship between students' ages and marks.
- **Heatmap:** Displays the correlation between age and marks.

 7. Results and Observations

After running the program, I obtained the following results:

| Analysis | Result |
|---|---:|
| Total Students | 5 |
| Average Marks | 87.2 |
| Highest Marks | 95 |
| Lowest Marks | 78 |
| Top Scorer | Priya |
| Lowest Scorer | Sita |
| Missing Values | 0 |

Observations:

- Priya obtained the highest marks with a score of 95.
- Sita obtained the lowest marks with a score of 78.
- The average marks of all five students are 87.2.
- No missing values were found in the dataset.
- The generated graphs provide a clear comparison of student performance.

 8. How to Run the Project

Follow these steps to execute the program:

1. Install Python on your computer.
2. Install the required libraries using the following command:

   `py -m pip install pandas matplotlib seaborn`

3. Keep `main_analysis.py` and `students.csv` in the same folder.
4. Open `main_analysis.py` using Python IDLE.
5. Press **F5** to execute the program.
6. View the analysis results and generated graphs.


## 9. Output Files

After successful execution, the program displays the student details and analysis results.

It also generates and saves the following graph images:

- `bar_chart.png`
- `scatter_plot.png`
- `heatmap.png`

These images can be viewed separately to understand the results of the analysis.

 ##10. Learning Experience

While developing this project, I gained practical experience in:

- Reading and handling CSV files using Pandas.
- Working with DataFrames and analysing data.
- Calculating basic statistical values.
- Identifying and checking missing values.
- Creating visualizations using Matplotlib and Seaborn.
- Organizing project files and executing Python programs.

 ##11. Conclusion

Through this project, I gained a better understanding of how Python can be used for basic data analysis. I learned how to work with student datasets, perform calculations, check data quality, and present information through graphs.

Overall, developing this project was a valuable learning experience that helped me improve my Python programming skills and gain practical knowledge of data analysis libraries.

**Internship Domain:** Python Development
