import pandas as pd
import plotly.graph_objects as go

# Load the data
df = pd.read_csv('brahma_kumaris_timeline.csv')

# Create event categories based on content
def categorize_event(event, description):
    event_lower = event.lower()
    desc_lower = description.lower()
    
    if 'foundation' in event_lower or 'founded' in event_lower or '1936' in str(event):
        return 'Foundation'
    elif 'brahma' in event_lower and ('role' in event_lower or 'transition' in event_lower or 'death' in desc_lower or 'passed away' in desc_lower):
        return 'Leadership'
    elif 'un' in event_lower or 'united nations' in desc_lower or 'consultative status' in desc_lower:
        return 'UN Recognition'
    elif 'center' in desc_lower or 'expansion' in desc_lower or 'international' in desc_lower or 'global' in desc_lower or 'world' in desc_lower:
        return 'Expansion'
    else:
        return 'Organizational'

# Apply categorization
df['Category'] = df.apply(lambda row: categorize_event(row['Event'], row['Description']), axis=1)

# Truncate event names to 15 characters max
df['Event_Short'] = df['Event'].str[:15]

# Define y-positions for each category to create lanes
category_positions = {
    'Foundation': 5,
    'Leadership': 4,
    'Expansion': 3,
    'UN Recognition': 2,
    'Organizational': 1
}

# Create the timeline chart
fig = go.Figure()

# Define colors for each category
color_map = {
    'Foundation': '#1FB8CD',
    'Leadership': '#DB4545', 
    'Expansion': '#2E8B57',
    'UN Recognition': '#5D878F',
    'Organizational': '#D2BA4C'
}

# Add scatter points and lines for each category
for category in df['Category'].unique():
    category_data = df[df['Category'] == category].sort_values('Year')
    y_pos = category_positions[category]
    
    # Add connecting line for each category
    fig.add_trace(go.Scatter(
        x=category_data['Year'],
        y=[y_pos] * len(category_data),
        mode='lines',
        line=dict(
            color=color_map.get(category, '#1FB8CD'),
            width=2,
            dash='dot'
        ),
        showlegend=False,
        hoverinfo='skip'
    ))
    
    # Add scatter points
    fig.add_trace(go.Scatter(
        x=category_data['Year'],
        y=[y_pos] * len(category_data),
        mode='markers+text',
        marker=dict(
            size=10,
            color=color_map.get(category, '#1FB8CD'),
            symbol='circle',
            line=dict(width=2, color='white')
        ),
        text=category_data['Event_Short'],
        textposition='top center',
        textfont=dict(size=10),
        name=category,
        hovertemplate='<b>%{customdata[0]}</b><br>Year: %{x}<br>%{customdata[1]}<extra></extra>',
        customdata=list(zip(category_data['Event'], category_data['Description']))
    ))

# Add category labels on y-axis
fig.add_trace(go.Scatter(
    x=[1934] * len(category_positions),
    y=list(category_positions.values()),
    mode='text',
    text=list(category_positions.keys()),
    textposition='middle right',
    textfont=dict(size=12, color='black'),
    showlegend=False,
    hoverinfo='skip'
))

# Update layout
fig.update_layout(
    title='Brahma Kumaris Timeline',
    xaxis_title='Year',
    xaxis=dict(
        range=[1933, 2026],
        tickmode='linear',
        tick0=1940,
        dtick=10,
        showgrid=True,
        gridwidth=1,
        gridcolor='lightgray'
    ),
    yaxis=dict(
        range=[0.5, 5.5],
        showticklabels=False,
        showgrid=False,
        zeroline=False
    ),
    legend=dict(
        orientation='h',
        yanchor='bottom',
        y=1.05,
        xanchor='center',
        x=0.5
    ),
    showlegend=True
)

# Update traces to prevent clipping
fig.update_traces(cliponaxis=False)

# Save the chart
fig.write_image('timeline_chart.png')
fig.write_image('timeline_chart.svg', format='svg')

print("Multi-lane timeline chart created successfully!")
print(f"Categories: {df['Category'].value_counts().to_dict()}")