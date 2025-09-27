import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1
df =pd.read_csv('medical_examination.csv')
# 2
BMI = df['weight']/((df['height']*0.01)**2)
BMI_check = (BMI > 25).astype(int)
df['overweight']= BMI_check
# 3
cholesterol_check = (df['cholesterol'] >1).astype(int)
gluc_check = (df['gluc'] >1).astype(int)
df['cholesterol'] = cholesterol_check
df['gluc'] = gluc_check
# 4
def draw_cat_plot():
    # 5
    df_cat  = pd.melt(df[['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight', 'cardio']], 
         id_vars='cardio',        
         var_name='category', 
         value_name='value')
    # 6
    df_cat  = pd.melt(df[['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight', 'cardio']], 
         id_vars='cardio',        
         var_name='category', 
         value_name='value')
    # 7,8
    fig =sns.catplot(
    data=df_cat,
    x="category", 
    hue="value",
    col="cardio",
    kind="count"
    )
    # 9
    fig.savefig('catplot.png')
    return fig


# 10
def draw_heat_map():
    # 11
    df_heat =pd.read_csv('medical_examination.csv')
    BMI = df_heat['weight']/((df_heat['height']*0.01)**2)
    BMI_check = (BMI > 25).astype(int)
    df_heat['overweight']= BMI_check
    cholesterol_check = (df_heat['cholesterol'] >1).astype(int)
    gluc_check = (df_heat['gluc'] >1).astype(int)
    df_heat['cholesterol'] = cholesterol_check
    df_heat['gluc'] = gluc_check
    df_heat = df_heat.drop(df_heat[df_heat['ap_lo'] > df_heat['ap_hi']].index)
    df_heat = df_heat.drop(df_heat[df_heat['height'] < df_heat['height'].quantile(0.025)].index)
    df_heat = df_heat.drop(df_heat[df_heat['height'] > df_heat['height'].quantile(0.975)].index)
    df_heat = df_heat.drop(df_heat[df_heat['weight'] < df_heat['weight'].quantile(0.025)].index)
    df_heat = df_heat.drop(df_heat[df_heat['weight'] > df_heat['weight'].quantile(0.975)].index)

    # 12
    corr = df_heat.corr()
    # 13
    mask = np.triu(np.ones_like(corr, dtype=bool))
    # 14
    fig, ax = plt.subplots(figsize=(10, 8))

    # 15
    sns.heatmap(corr, mask=mask, cmap="coolwarm", ax=ax)
    # 16
    fig.savefig('heatmap.png')
    return fig