import re
import math
import string
import textstat
import nltk
from statistics import stdev
from collections import Counter
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import wordnet
from nltk import pos_tag
from nltk.sentiment.vader import SentimentIntensityAnalyzer


# ── Class ─────────────────────────────────────────────────────────────────────

class CalculateMetrics:
    def __init__(self, essay):
        self.essay = essay
        self.sentences = nltk.sent_tokenize(essay)
        # Filter out punctuation tokens
        self.words = [
            w for w in nltk.word_tokenize(essay)
            if w not in string.punctuation
        ]

    # ── Readability ───────────────────────────────────────────────────────────

    def flesch_reading_ease(self):
        """Flesch Reading Ease score"""
        return textstat.flesch_reading_ease(self.essay)

    def gunning_fog_index(self):
        """Gunning Fog Index (estimates years of education needed to understand)."""
        return textstat.gunning_fog(self.essay)

    def difficult_word_count(self):
        """Count of words considered difficult 
        (Based on textstat's Dale-Chall list)."""

        return textstat.difficult_words(self.essay)

    # ── Lexical & Vocabulary ──────────────────────────────────────────────────

    def get_type_token_ratio(self):
        """Type-Token Ratio: measures vocabulary diversity."""
        tokens = [t for t in word_tokenize(self.essay.lower()) 
                  if t.isalpha()]
        
        if not tokens:
            return 0
        return len(set(tokens)) / len(tokens)

    def hapax_legomena_ratio(self):
        """Proportion of words that appear exactly once (rarity of unique words)."""
        tokens = [w.lower() for w in self.words if w.isalpha()]
        if not tokens:
            return 0
        freq = Counter(tokens)
        hapax = sum(1 for count in freq.values() if count == 1)
        return hapax / len(tokens)

    def average_word_length(self):
        """Mean number of characters per word."""
        alpha_words = [w for w in self.words if w.isalpha()]
        if not alpha_words:
            return 0
        return sum(len(w) for w in alpha_words) / len(alpha_words)

    def syllables_per_word(self):
        """Average number of syllables per word."""
        if not self.words:
            return 0
        return textstat.syllable_count(self.essay) / len(self.words)

    def lexical_density(self):
        """Ratio of content words (nouns, verbs, adjectives, adverbs)
          to total tokens."""
        tokens = [w for w in self.words if w.isalpha()]
        if not tokens:
            return 0
        tagged = pos_tag(tokens)
        content_tags = {
            'NN', 'NNS', 'NNP', 'NNPS',
            'VB', 'VBD', 'VBG', 'VBN', 'VBP', 'VBZ',
            'JJ', 'JJR', 'JJS',
            'RB', 'RBR', 'RBS'
        }
        content_words = sum(1 for _, tag in tagged if tag in content_tags)
        return content_words / len(tokens)

    def nominalization_count(self):
        """Count of words with nominalizing 
        suffixes (-tion, -ness, -ment, -ity)."""

        pattern = re.compile(r'\b\w+(tion|ness|ment|ity)\b', 
                             re.IGNORECASE)
        
        return len(re.findall(pattern, self.essay))

    def conjunction_density(self):
        """Frequency of coordinating conjunctions 
        (and, but, or, etc.) per word."""

        if not self.words:
            return 0
        cc = {'and', 'but', 'or', 'nor', 'for', 'yet', 'so'}
        tokens = [w.lower() for w in self.words]
        count = sum(1 for t in tokens if t in cc)
        return count / len(tokens)

    # ── Syntactic ─────────────────────────────────────────────────────────────

    def average_sentence_length(self):
        """Mean number of words per sentence."""

        if not self.sentences:
            return 0
        return len(self.words) / len(self.sentences)

    def sentence_length_variance(self):
        """Standard deviation of per-sentence word counts"""

        if len(self.sentences) < 2:
            return 0
        sent_lengths = [
            len([w for w in word_tokenize(s) if 
                 w not in string.punctuation])
            for s in self.sentences
        ]
        return stdev(sent_lengths)

    def sentence_length_entropy(self):
        """Shannon entropy over the distribution of sentence lengths."""
        if not self.sentences:
            return 0
        lengths = [
            len([w for w in word_tokenize(s) if w not in string.punctuation])
            for s in self.sentences
        ]
        freq = Counter(lengths)
        total = len(lengths)
        return -sum((c / total) * math.log2(c / total) for c in freq.values())

    def get_clauses_per_sentence(self):
        """Average number of clauses per sentence, 
        estimated via subordinating conjunctions."""
        if not self.sentences:
            return 0
        total_clauses = 0
        clause_indicators = re.compile(
            r'\b(because|since|although|though|whereas|while|if|when|wherever'
            r'|who|which|that|what|how)\b',
            re.IGNORECASE
        )
        for sent in self.sentences:
            matches = len(re.findall(clause_indicators, sent))
            total_clauses += matches + 1 
        return total_clauses / len(self.sentences)

    def get_passive_voice_count(self):
        """Count of sentences containing a 
        passive voice construction"""

        passive_pattern = re.compile(
            r'''\b(am|are|is|was|were|be|been|being)\s+
            (\w+ed|\w+en|\w+t)\b''',
            re.IGNORECASE
        )
        return sum(1 for s in self.sentences 
                   if re.search(passive_pattern, s))

    def question_sentence_ratio(self):
        """Proportion of sentences ending with '?'."""
        if not self.sentences:
            return 0
        return sum(1 for s in self.sentences if s.strip().endswith('?')) / len(self.sentences)

    def exclamation_sentence_ratio(self):
        """Proportion of sentences ending with '!'."""
        if not self.sentences:
            return 0
        return sum(1 for s in self.sentences if s.strip().endswith('!')) / len(self.sentences)

    # ── Semantic & Discourse ──────────────────────────────────────────────────

    def discourse_marker_count(self):
        """Count of transitional/discourse marker phrases"""
        markers = {
            'however', 'furthermore', 
            'moreover', 'therefore',
            'consequently', 'nevertheless', 
            'nonetheless', 'in conclusion', 
            'in summary','for example', 
            'for instance', 'in addition', 
            'on the other hand','as a result', 
            'in contrast', 'in fact', 'that said'
        }
        essay_lower = self.essay.lower()
        return sum(1 for m in markers if m in essay_lower)

    def hedge_word_count(self):
        """Count of hedging/epistemic uncertainty words"""
        hedges = {
            'perhaps', 'maybe', 'possibly', 
            'probably', 'likely', 'unlikely',
            'might', 'may', 'could', 
            'seem', 'seems', 'appear', 
            'appears','suggest', 'suggests', 
            'indicate', 'indicates', 'approximately',
            'generally', 'typically', 'often', 
            'sometimes', 'tend', 'tends'
        }
        tokens = [w.lower() for w in self.words]
        return sum(1 for t in tokens if t in hedges)

    def get_first_person_pronouns(self):
        """Count of first-person pronouns (singular and plural)."""
        first_person = {'i', 'me', 'my', 'mine', 'myself',
                        'we', 'us', 'our', 'ours', 'ourselves'}
        tokens = word_tokenize(self.essay.lower())
        return sum(1 for t in tokens if t in first_person)

    def sentiment_polarity(self):
        """Compound VADER sentiment score"""
        sia = SentimentIntensityAnalyzer()
        return sia.polarity_scores(self.essay)['compound']

    # ── Surface & Structural ──────────────────────────────────────────────────

    def punctuation_count(self):
        """Total number of punctuation characters in the essay."""
        return sum(1 for char in self.essay 
                   if char in string.punctuation)

    def quotation_count(self):
        """Number of quoted strings (double or single quotes)."""
        double = len(re.findall(r'"[^"]+"', self.essay))
        single = len(re.findall(r"'[^']+'", self.essay))
        return double + single

    def paragraph_count(self):
        """Number of non-empty paragraphs."""
        return len([p for p in self.essay.split('\n') if p.strip()])

    def average_paragraph_length(self):
        """Mean word count per paragraph."""
        paragraphs = [p.strip() for p in self.essay.split('\n') 
                      if p.strip()]
        if not paragraphs:
            return 0
        lengths = [
            len([w for w in word_tokenize(p) if w not 
                 in string.punctuation])
            for p in paragraphs
        ]
        return sum(lengths) / len(lengths)
    
    