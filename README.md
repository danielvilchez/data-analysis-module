# Overview

As a software developer, I am working to strengthen my skills in data analysis, data processing, and Python automation. This project focuses on analyzing a large retail dataset to extract meaningful insights using code. By writing my own analysis tools instead of relying on spreadsheets, I can better understand how to manipulate, clean, and visualize data programmatically.

The dataset used in this project is the Sample Superstore dataset, which contains sales transactions from a fictional retail company. It includes information about orders, products, quantities, dates, profits, and customer segments.

Dataset source: https://www.kaggle.com/datasets/vivek468/superstore-dataset-final


[Software Demo Video](https://youtu.be/t-lPms3GpH0)

# Data Analysis Results
1. Which products are the best sellers?

Based on total units sold, the top-selling products are:
```
Staples                                                       215
Staple envelope                                               170
Easy-staple paper                                             150
Staples in misc. colors                                        86
KI Adjustable-Height Table                                     74
Storex Dura Pro Binders                                        71
Avery Non-Stick Binders                                        71
GBC Premium Transparent Covers with Diagonal Lined Pattern     67
Situations Contoured Folding Chairs, 4/Set                     64
Staple-based wall hangings                                     62
```

* Which month has the highest sales?

The month with the highest total revenue is: 
```
2017-11    118447.8250
```

Additional high-selling months include:  
```
2016-12     96999.0430
2017-09     87866.6520
2017-12     83829.3188
2014-09     81777.3508
```

A line chart showing monthly sales trends was also generated:
![Monthly Sales Chart](ventas_por_mes.png)

# Development Environment

The development environment used for this project included:

* Visual Studio Code
* Windows 11
* Python 3.12
* Virtual environment (.venv)

Programming language and libraries:
* Python
* pandas — for loading and analyzing the dataset
* matplotlib — for generating the monthly sales chart
* openpyxl (optional if exporting data later)

# Useful Websites

These resources were helpful during development:
* [Pandas Documentation](https://pandas.pydata.org/docs/)
* [Matplotlib Documentation](https://matplotlib.org/stable/users/index.html)
* [Kaggle Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final?resource=download)
* [W3Schools Python](https://www.w3schools.com/python/)
* [Real Python](https://realpython.com/)

# Future Work

Possible improvements for future versions of this project include:
* Adding more business questions (profit by category, shipping cost analysis, customer segmentation)
* Creating interactive dashboards using libraries such as Plotly.
* Exporting results into Excel or PDF reports.
