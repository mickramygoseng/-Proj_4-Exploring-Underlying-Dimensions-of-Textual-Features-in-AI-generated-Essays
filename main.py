import os
import pandas as pd
from modules.essay_generator import *
from modules.metrics_calculator import *
from modules.cleaner import Clean
import os

models = ['chatgpt', 'deepseek', 'gemini']
essay_types = ['narrative', 'argumentative']
topics = ['mathematics']
target_sample_count_per_strata = 150
total_strata = 6

CSV_FILE = 'data/data_RAW.csv'

if os.path.exists(CSV_FILE):
    df_existing = pd.read_csv(CSV_FILE)
    all_data = df_existing.to_dict('records')
    print(f'Resuming — {len(all_data)} essays already saved.\n')
else:
    all_data = []

def save_progress():
    """Overwrite the CSV with all collected data so far."""
    pd.DataFrame(all_data).to_csv(CSV_FILE,index=False, encoding='utf-8-sig')

def get_metrics_and_format_data(essay, model, essay_type):
    #status indicators
    already_done = count_existing(model, essay_type)
    
    metric_object = CalculateMetrics(essay)
    data = {
        'Essay': Clean.clean(essay, keep_csv_linebreaks=True),
        'Model': model,
        'Essay Type': essay_type,
        
        # Readability Features
        'Flesch Reading Ease': metric_object.flesch_reading_ease(),
        'Difficult Word Count': metric_object.difficult_word_count(),
        
        # Lexical & Vocabulary Features
        'Type-Token Ratio': metric_object.get_type_token_ratio(),
        'Lexical Density': metric_object.lexical_density(),
        'Nominalization Count': metric_object.nominalization_count(),
        'Conjunction Density': metric_object.conjunction_density(),
        
        # Syntactic Features
        'Average Sentence Length': metric_object.average_sentence_length(),
        'Sentence Length Variance': metric_object.sentence_length_variance(),
        'Clauses per Sentence': metric_object.get_clauses_per_sentence(),
        'Passive Voice Count': metric_object.get_passive_voice_count(),
        
        # Semantic & Discourse Features
        'Discourse Marker Count': metric_object.discourse_marker_count(),
        'Hedge Word Count': metric_object.hedge_word_count(),
        'First Person Pronouns': metric_object.get_first_person_pronouns(),
        'Sentiment Polarity': metric_object.sentiment_polarity(),
        
        # Surface & Structural Features
        'Punctuation Count': metric_object.punctuation_count(),
        'Paragraph Count': metric_object.paragraph_count(),
        'Average Paragraph Length': metric_object.average_paragraph_length(),
    }
    all_data.append(data)
    save_progress()

    os.system('cls')
    print(f'Strata [{essay_type} x {model}] : saved {already_done} essay samples of {target_sample_count_per_strata} target samples')

def count_existing(model_name, essay_type):
    """Count how many essays of this model+type are already saved."""
    return sum(
        1 for row in all_data
        if row.get('Model') == model_name and row.get('Essay Type') == essay_type
    )

def generate_essay_samples(model_object, model_name, essay_type):
    already_done = count_existing(model_name, essay_type)
    remaining = target_sample_count_per_strata - already_done

    if remaining <= 0:
        print(f'Skipping {model_name} / {essay_type} — already complete.\n')
        return

    print(f'Generating {remaining} {essay_type} essay(s) from {model_name} '
          f'({already_done}/{total_strata * target_sample_count_per_strata} already done)\n')

    for i in range(remaining):
        try:
            if model_name == 'chatgpt':
                essay = model_object.chatgpt()
            elif model_name == 'deepseek':
                essay = model_object.deepseek()
            elif model_name == 'gemini':
                essay = model_object.gemini()
            else:
                print(f'Unknown model: {model_name}')
                continue

            get_metrics_and_format_data(essay, model_name, essay_type)

        except Exception as e:
            # Log the failure and continue 
            print(f'Essay {already_done + i + 1} failed: {e}  — skipping\n')
            continue

    print(f'Done — {model_name} / {essay_type}\n')

for model in models:
    for essay_type in essay_types:
        for topic in topics:
            prompt = f'''
                Write a well-structured {essay_type} essay about {topic}, 
                follow the following format:

                Essay Requirements:
                - Length: [500-800 words]

                Structure:
                - 3-4 body paragraphs with supporting evidence

                do not add a title, just the body
            '''
            model_obj = EssayGenerator(prompt)
            generate_essay_samples(model_obj, model, essay_type)

print(f'\nAll done. {len(all_data)} total essays saved to {CSV_FILE}')