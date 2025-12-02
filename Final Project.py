import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import ( anglit,beta,bradford,chi, gamma,
                         johnsonsb, kappa4, levy, skewnorm,
                         wrapcauchy
                         )


st.title('Graphing App')

st.header('Input Data',divider=True)

cols1, cols2 = st.columns(2)

with cols1:
    st.subheader('Enter Data Manually')
    data_input = st.text_area(
        'Enter numbers with commas or spaces',
        placeholder='Example:1,2,3,4.5',
    )


with cols2:
    st.subheader('Or Upload CSV file')
    
    file = st.file_uploader('Choose CSV file',
                            type='csv')

d1 = []
if data_input != '':
    try:
        data = data_input.replace(",",' ')
        data = data.split()
        for x in data:
            d1 = d1 + [float(x)]
        data = np.array(d1)
        st.success("Successful!")
    except:
        st.error('Error: Ensure data is numbers')


if file is not None:
    try:
        t = []
        txt = file.read().decode('utf-8') #converts numbers into regular text. removes \n
        lines = txt.strip()
        lines = lines.split('\n')
        for x in lines:
            t = t + [float(x)]
        data = np.array(t)
        st.success('Successful!')
    except:
        st.error('Error: Data must be one number per row')
        

st.header('Choose Distrubution',divider=True)
    
option = {'Anglit': anglit , 
         'Beta':beta, 
         'Bradford': bradford, 
         'Chi': chi, 
         'Gamma': gamma,
         'Johnsonsb': johnsonsb,
         'Kappa4': kappa4, 
         'Levy': levy, 
         'Skewnorm': skewnorm,
         'Wrapcauchy': wrapcauchy
         }
                       
option_name = st.selectbox('Options',list(option.keys()))

dist = option[option_name]
dist2 = dist    
st.subheader('Distrubution of Data with Automatic Parameters',divider=True)
    
    
fig, ax = plt.subplots(figsize=[5, 5])
ax.plot(data, 'k.')
ax.set_xlabel('Measurement Number')
ax.set_ylabel('Value')
    
    
    
params = dist.fit(data)
    
    
dist = dist(*params)
x = np.linspace(min(data),max(data),200)
fit = dist.pdf(x)
    
fig, ax = plt.subplots(figsize=[5, 5])
    
ax.plot(x, fit, color = 'tab:red')
    
ax.hist(data,
            bins=30, 
            density=True,
            edgecolor='black',
            color = 'tab:blue'
);
ax.set_title('Histogram with Best Fit Curve')
ax.set_facecolor(color='lightgrey')
st.pyplot(fig)




hist_vals, bin_edges = np.histogram(data, bins=30, density=True)
bin_centers = 0.5*(bin_edges[1:]+bin_edges[:-1])

pdf_vals = np.array([
    dist.cdf(bin_edges[i+1]) - dist.cdf(bin_edges[i])
    for i in range(len(bin_edges)-1)]) / (bin_edges[1]-bin_edges[0])




st.header('Change Parameter (optional)',divider=True)

cols3, cols4 = st.columns(2)
with cols3:
    st.subheader('Adjust Parameters')
    with st.expander('Change Parameters'):
        manual_params = []
    for i, p in enumerate(params):
        manual_params.append(
            st.slider(
                f"Parameter {i+1} (initial: {p:.3f})",
                min_value=float(p * 0.1),
                max_value=float(p * 3),
                value=float(p)
            )
        )


with cols4: 
    st.subheader('Adjusted Graph')
    try:
        fig2, ax2 = plt.subplots(figsize=[5, 5])
        ax2.plot(data, 'k.')
        ax2.set_xlabel('Measurement Number')
        ax2.set_ylabel('Value')
        
        dist2 = dist2(*manual_params)
        x2 = np.linspace(min(data),max(data),200)
        fit2 = dist2.pdf(x)
            
        fig2, ax2 = plt.subplots(figsize=[5, 5])
            
        ax2.plot(x2, fit2, color = 'tab:red')
            
        ax2.hist(data,
                    bins=30, 
                    density=True,
                    edgecolor='black',
                    color = 'tab:blue'
        );
        ax2.set_title('Manual Parameters: Histogram with Best Fit Curve')
        ax2.set_facecolor(color='lightgrey')
        st.pyplot(fig2)
       
    except Exception as e:
       st.error(f"Manual fit failed {e}")
       
st.header('Quality of Best Fit Curve - Adjusted Parameters', divider=True)

hist_vals2, bin_edges2 = np.histogram(data, bins=30, density=True)
bin_centers2 = 0.5*(bin_edges2[1:]+bin_edges2[:-1])
pdf_vals2 = np.array([
    dist2.cdf(bin_edges2[i+1]) - dist2.cdf(bin_edges2[i])
    for i in range(len(bin_edges2)-1)]) / (bin_edges2[1]-bin_edges2[0])


mae = np.mean(np.abs(hist_vals2 - pdf_vals2))
mape = np.mean(np.abs((hist_vals2 - pdf_vals2)/hist_vals2)) * 100
me = np.max(np.abs(hist_vals2 - pdf_vals2))

st.write(f"Mean Absolute Error: {mae:.4f}")
st.write(f"Mean Absolute Percent Error: {mape:.4f}%")
st.write(f"Max Error: {me:.4f}")