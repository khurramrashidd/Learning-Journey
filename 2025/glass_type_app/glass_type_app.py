# Importing the necessary Python modules.
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st

from sklearn.model_selection import train_test_split
from sklearn.metrics import ConfusionMatrixDisplay

# ML classifier Python modules
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression 

# Setting page config to use a wider layout for better visualization display
st.set_page_config(layout="wide")

# --- Helper Function for Plotting (Best Practice) ---
def show_plot(fig):
    """Displays the matplotlib figure in Streamlit and closes it."""
    st.pyplot(fig)
    plt.close(fig) # Explicitly close the figure to free up memory

# Loading the dataset. Using st.cache_data for data loading
@st.cache_data
def load_data():
    file_path = "glass-types.csv"
    df = pd.read_csv(file_path, header = None)
    # Droping the 0th column as it contains only the serial numbers.
    df.drop(columns = 0, inplace = True)
    column_headers = ['RI', 'Na', 'Mg', 'Al', 'Si', 'K', 'Ca', 'Ba', 'Fe', 'GlassType']
    columns_dict = {}
    # Renaming columns with suitable column headers.
    for i in df.columns:
        columns_dict[i] = column_headers[i - 1]
        # Rename the columns.
        df.rename(columns_dict, axis = 1, inplace = True)

    return df

glass_df = load_data() 

# Creating the features data-frame holding all the columns except the last column.
X = glass_df.iloc[:, :-1]

# Creating the target series that holds last column.
y = glass_df['GlassType']

# Spliting the data into training and testing sets.
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.3, random_state = 42)

# Using st.cache_data for the prediction function
@st.cache_data
def prediction(model, ri, na, mg, al, si, k, ca, ba, fe):
    features = np.array([[ri, na, mg, al, si, k, ca, ba, fe]])
    glass_type = model.predict(features)[0]
    
    # Mapping the glass type integer to a descriptive string
    glass_type_map = {
        1: "BUILDING WINDOWS FLOAT PROCESSED",
        2: "BUILDING WINDOWS NON FLOAT PROCESSED",
        3: "VEHICLE WINDOWS FLOAT PROCESSED",
        4: "VEHICLE WINDOWS NON FLOAT PROCESSED",
        5: "CONTAINERS",
        6: "TABLEWARE",
        7: "HEADLAMPS"
    }
    
    return glass_type_map.get(glass_type, "Unknown Glass Type")


# Add title on the main page and in the sidebar.
st.title("Glass Type Predictor")
st.sidebar.title("Exploratory Data Analysis")

# Using if statement, display raw data on the click of the checkbox.
if st.sidebar.checkbox("Show raw data"):
    st.subheader("Full Dataset")
    st.dataframe(glass_df)

# Sidebar subheader for scatter plot
st.sidebar.subheader("Scatter Plot")

# REMOVED: st.set_option('deprecation.showPyplotGlobalUse', False)

# Choosing x-axis values for scatter plots.
features_list = st.sidebar.multiselect("Select the x-axis values:", 
                                         ('RI', 'Na', 'Mg', 'Al', 'Si', 'K', 'Ca', 'Ba', 'Fe'))
# Creating scatter plots.
for feature in features_list:
    st.subheader(f"Scatter plot between {feature} and GlassType")
    # REFACTOR: Using plt.subplots and passing fig explicitly
    fig, ax = plt.subplots(figsize = (12, 6))
    sns.scatterplot(x = feature, y = 'GlassType', data = glass_df, ax=ax)
    show_plot(fig)

# Add a subheader in the sidebar with label "Visualisation Selector"
st.sidebar.subheader("Visualisation Selector")

# Add a multiselect in the sidebar with label 'Select the Charts/Plots:'
plot_types = st.sidebar.multiselect("Select the charts or plots:", 
                                        ('Histogram', 'Box Plot', 'Count Plot', 'Pie Chart', 'Correlation Heatmap', 'Pair Plot'))


# S1.2: Create histograms for the selected features using the 'selectbox' widget.
if 'Histogram' in plot_types:
    st.subheader("Histogram")
    columns = st.sidebar.selectbox("Select the column to create its histogram",
                                  ('RI', 'Na', 'Mg', 'Al', 'Si', 'K', 'Ca', 'Ba', 'Fe'))
    # REFACTOR: Using plt.subplots and passing fig explicitly
    fig, ax = plt.subplots(figsize = (12, 6))
    ax.set_title(f"Histogram for {columns}")
    ax.hist(glass_df[columns], bins = 'sturges', edgecolor = 'black')
    show_plot(fig)


# S1.3: Create box plots for the selected column using the 'selectbox' widget.
if 'Box Plot' in plot_types:
  st.subheader("Box Plot")
  columns = st.sidebar.selectbox('Select the column to create its box plot',
                                 ('RI', 'Na', 'Mg', 'Al', 'Si', 'K', 'Ca', 'Ba', 'Fe')) 
  # REFACTOR: Using plt.subplots and passing fig explicitly
  fig, ax = plt.subplots(figsize= (16, 6))
  ax.set_title(f"Boxplot for {columns}")
  ax.boxplot(glass_df[columns])
  show_plot(fig)

# S1.4: Create count plot, pie chart, correlation heatmap and pair plot.
if 'Count Plot' in plot_types:
    st.subheader("Count plot of Glass Types")
    # REFACTOR: Using plt.subplots and passing fig explicitly
    fig, ax = plt.subplots(figsize = (10, 6))
    sns.countplot(x = 'GlassType', data = glass_df, ax=ax)
    show_plot(fig)

if 'Pie Chart' in plot_types:
    st.subheader("Pie Chart of Glass Type Distribution")
    pie_data = glass_df['GlassType'].value_counts()
    # REFACTOR: Using plt.subplots and passing fig explicitly
    fig, ax = plt.subplots(figsize = (5, 5))
    ax.pie(pie_data, labels = pie_data.index, autopct = '%1.2f%%', 
            startangle = 30, explode = np.linspace(.06, .16, 6))
    show_plot(fig)

if 'Correlation Heatmap' in plot_types:
    st.subheader("Correlation Heatmap")
    # REFACTOR: Using plt.subplots and passing fig explicitly
    fig, ax = plt.subplots(figsize = (10, 6))
    sns.heatmap(glass_df.corr(), annot = True, cmap='coolwarm', fmt=".2f", ax=ax)
    bottom, top = ax.get_ylim()
    ax.set_ylim(bottom + 0.5, top - 0.5)
    show_plot(fig)
    

if 'Pair Plot' in plot_types:
    st.subheader("Pair Plots")
    # PairPlot returns a special object (PairGrid/Figure). We use plt.figure().get_axes()[0].figure 
    # to grab the figure object it creates, which works implicitly with st.pyplot()
    # However, to explicitly pass it to st.pyplot(), we need a different approach:
    pair_grid = sns.pairplot(glass_df, hue='GlassType', palette='viridis') 
    st.pyplot(pair_grid.fig)
    plt.close(pair_grid.fig)
    


# S2.1: Add 9 slider widgets for accepting user input for 9 features.
st.sidebar.subheader("Select your values:")
ri = st.sidebar.slider("Input RI (Refractive Index)", float(glass_df['RI'].min()), float(glass_df['RI'].max()))
na = st.sidebar.slider("Input Na (Sodium)", float(glass_df['Na'].min()), float(glass_df['Na'].max()))
mg = st.sidebar.slider("Input Mg (Magnesium)", float(glass_df['Mg'].min()), float(glass_df['Mg'].max()))
al = st.sidebar.slider("Input Al (Aluminum)", float(glass_df['Al'].min()), float(glass_df['Al'].max()))
si = st.sidebar.slider("Input Si (Silicon)", float(glass_df['Si'].min()), float(glass_df['Si'].max()))
k = st.sidebar.slider("Input K (Potassium)", float(glass_df['K'].min()), float(glass_df['K'].max()))
ca = st.sidebar.slider("Input Ca (Calcium)", float(glass_df['Ca'].min()), float(glass_df['Ca'].max()))
ba = st.sidebar.slider("Input Ba (Barium)", float(glass_df['Ba'].min()), float(glass_df['Ba'].max()))
fe = st.sidebar.slider("Input Fe (Iron)", float(glass_df['Fe'].min()), float(glass_df['Fe'].max()))


# S3.1: Add a subheader and multiselect widget.
st.sidebar.subheader("Choose Classifier")

classifier = st.sidebar.selectbox('Classifier', 
                                  ("Support Vector Machine", 'Random Forest Classifier', 'Logistic Regression'))

# S4.1: Implement SVM with hyperparameter tuning
if classifier == 'Support Vector Machine':
    st.sidebar.subheader("Model Hyperparameters")
    c_value = st.sidebar.number_input("C (Regularization Parameter)", 0.01, 10.0, value=1.0, step = 0.01)
    kernel_input = st.sidebar.radio("Kernel", ("linear", "rbf", "poly"), index=1)
    gamma_input = st.sidebar.number_input("Gamma", 0.01, 10.0, value=1.0, step = 0.01)

    if st.sidebar.button('Classify'):
        st.subheader("Support Vector Machine (SVC)")
        
        @st.cache_resource
        def train_svc(C, kernel, gamma):
             svc_model = SVC(C = C, kernel = kernel, gamma = gamma, random_state=42)
             svc_model.fit(X_train,y_train)
             return svc_model

        svc_model = train_svc(c_value, kernel_input, gamma_input)
        
        accuracy = svc_model.score(X_test, y_test)
        glass_type = prediction(svc_model, ri, na, mg, al, si, k, ca, ba, fe)
        
        st.success(f"The Type of glass predicted is: **{glass_type}**")
        st.info(f"Test Accuracy: **{accuracy.round(4)}**")
        
        st.subheader("Confusion Matrix")
        # REFACTOR: Use ConfusionMatrixDisplay
        fig, ax = plt.subplots()
        ConfusionMatrixDisplay.from_estimator(svc_model, X_test, y_test, ax=ax, cmap=plt.cm.Blues)
        show_plot(fig)


# S5.1: Implement Random Forest Classifier with hyperparameter tuning.
if classifier == 'Random Forest Classifier':
    st.sidebar.subheader("Model Hyperparameters")
    n_estimators_input = st.sidebar.number_input("Number of trees in the forest", 100, 5000, value=500, step = 10)
    max_depth_input = st.sidebar.number_input("Maximum depth of the tree", 1, 100, value=5, step = 1)
        
    if st.sidebar.button('Classify'):
        st.subheader("Random Forest Classifier")
        
        @st.cache_resource
        def train_rf(n_estimators, max_depth):
             rf_clf= RandomForestClassifier(n_estimators = n_estimators, max_depth = max_depth, n_jobs = -1, random_state=42)
             rf_clf.fit(X_train,y_train)
             return rf_clf
             
        rf_clf = train_rf(n_estimators_input, max_depth_input)
        
        accuracy = rf_clf.score(X_test, y_test)
        glass_type = prediction(rf_clf, ri, na, mg, al, si, k, ca, ba, fe)
        
        st.success(f"The Type of glass predicted is: **{glass_type}**")
        st.info(f"Test Accuracy: **{accuracy.round(4)}**")

        st.subheader("Confusion Matrix")
        # REFACTOR: Use ConfusionMatrixDisplay
        fig, ax = plt.subplots()
        ConfusionMatrixDisplay.from_estimator(rf_clf, X_test, y_test, ax=ax, cmap=plt.cm.Blues)
        show_plot(fig)

# S1.1: Implement Logistic Regression with hyperparameter tuning
if classifier == 'Logistic Regression':
    st.sidebar.subheader("Model Hyperparameters")
    c_value = st.sidebar.number_input("C (Inverse of Regularization Strength)", 0.01, 10.0, value=1.0, step = 0.01)
    max_iter_input = st.sidebar.number_input("Maximum iterations", 10, 1000, value=100, step = 10)
    
    if st.sidebar.button('Classify'):
        st.subheader("Logistic Regression")
        
        @st.cache_resource
        def train_log_reg(C, max_iter):
             log_reg = LogisticRegression(C = C, max_iter = max_iter, solver='liblinear', random_state=42) 
             log_reg.fit(X_train, y_train)
             return log_reg

        log_reg = train_log_reg(c_value, max_iter_input)

        accuracy = log_reg.score(X_test, y_test)
        glass_type = prediction(log_reg, ri, na, mg, al, si, k, ca, ba, fe)
        
        st.success(f"The Type of glass predicted is: **{glass_type}**")
        st.info(f"Test Accuracy: **{accuracy.round(4)}**")
        
        st.subheader("Confusion Matrix")
        # REFACTOR: Use ConfusionMatrixDisplay
        fig, ax = plt.subplots()
        ConfusionMatrixDisplay.from_estimator(log_reg, X_test, y_test, ax=ax, cmap=plt.cm.Blues)
        show_plot(fig)

# Adding the requested note to the sidebar
st.sidebar.markdown('***')
st.sidebar.markdown('**📘 Note: These projects were created during my learning journey at WhiteHat Jr.**')