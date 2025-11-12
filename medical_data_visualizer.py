import pandas as pd 
import matplotlib.pylab as plt
import seaborn as sns
import numpy as np

df = pd.read_csv("medical_data_visualizer.csv",sep =';')

print(df.columns.tolist())  # Check column names
print(df.head())  # Preview data

# Use exact column names (adjust if different)
df['BMI'] = df['weight'] / ((df['height']/100)**2)
df['overweight'] = (df['BMI'] > 25).astype(int)
 
print(df.columns.tolist())
print(df.head(10)) 

df['cholesterol'] = (df['cholesterol']>1).astype(int)
df['gluc']  = (df['gluc']>1).astype(int)

print(df.columns.tolist())
print(df.head(10)) 

def draw_cat_plot():
    df_cat = pd.melt(df,
                     id_vars=['cardio'],
                     value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'])
# Group and reformat the data to show counts
    df_cat = df_cat.groupby(['cardio', 'variable', 'value']).size().reset_index(name='total')

    # Draw the catplot
    fig = sns.catplot(x='variable', y='total', hue='value', col='cardio',
                      data=df_cat, kind='bar').fig

    return fig
# 5. Draw the Heat Map
def draw_heat_map():
    # Clean the data
    df_heat = df[
        (df['ap_lo'] <= df['ap_hi']) &
        (df['height'] >= df['height'].quantile(0.025)) &
        (df['height'] <= df['height'].quantile(0.975)) &
        (df['weight'] >= df['weight'].quantile(0.025)) &
        (df['weight'] <= df['weight'].quantile(0.975))
    ]
    
    # Calculate the correlation matrix
    corr = df_heat.corr()

    # Generate a mask for the upper triangle
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # Set up the matplotlib figure
    fig, ax = plt.subplots(figsize=(12, 10))

    # Draw the heatmap
    sns.heatmap(corr, mask=mask, annot=True, fmt=".1f", cmap='coolwarm', square=True, cbar_kws={"shrink": .5})

    return fig