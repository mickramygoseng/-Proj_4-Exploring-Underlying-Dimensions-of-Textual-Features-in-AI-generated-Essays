from sklearn.preprocessing import StandardScaler
import pandas as pd

dataset_name = "data_RAW"

df = pd.read_csv(f"data/{dataset_name}.csv")
variables = [
    # Readability Features
    'Flesch Reading Ease',
    'Difficult Word Count',
    
    # Lexical & Vocabulary Features
    'Type-Token Ratio',
    'Lexical Density',
    'Nominalization Count',
    'Conjunction Density',
    
    # Syntactic Features
    'Average Sentence Length',
    'Sentence Length Variance',
    'Clauses per Sentence',
    'Passive Voice Count',
    
    # Semantic & Discourse Features
    'Discourse Marker Count',
    'Hedge Word Count',
    'First Person Pronouns',
    'Sentiment Polarity',
    
    # Surface & Structural Features
    'Punctuation Count',
    'Paragraph Count',
    'Average Paragraph Length'
]

# Keep the metadata columns
metadata = df[['Essay','Model', 'Essay Type']].copy()

# Scale only the feature variables
scaler = StandardScaler()
scaled_features = pd.DataFrame(
    scaler.fit_transform(df[variables]),
    columns=variables
)

# Reattach the metadata
df_scaled = pd.concat([metadata, scaled_features], axis=1)

# Save
df_scaled.to_csv(f'data/data_STANDARDIZED.csv', index=False)