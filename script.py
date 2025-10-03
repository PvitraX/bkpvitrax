# Let me organize the information gathered about Brahma Kumaris hierarchy and timeline
import pandas as pd
from datetime import datetime

# Create a comprehensive timeline of major events
timeline_data = [
    {"Year": 1936, "Event": "Foundation in Hyderabad Sindh", "Description": "Dada Lekhraj (Brahma Baba) has spiritual visions and starts Om Mandali"},
    {"Year": 1937, "Event": "Formation of Managing Committee", "Description": "Eight young women appointed to managing committee, including Om Radhe (later Mama)"},
    {"Year": 1938, "Event": "Social Opposition", "Description": "Anti-Om Mandali Committee formed, premises picketed on June 21"},
    {"Year": 1939, "Event": "Government Inquiry", "Description": "Tribunal appointed to investigate Om Mandali activities"},
    {"Year": 1942, "Event": "Role of Brahma Clarified", "Description": "Through trance messenger Pushpa, the role of Brahma and presence of Shiv Baba clarified"},
    {"Year": 1947, "Event": "Partition of India", "Description": "Organization maintains silence for protection during partition violence"},
    {"Year": 1950, "Event": "Move to Mount Abu", "Description": "Group of 400 members relocates from Karachi to Mount Abu, Rajasthan"},
    {"Year": 1952, "Event": "Public Teaching Begins", "Description": "Seven lesson course offered to public, first center opened in Delhi"},
    {"Year": 1954, "Event": "First International Delegation", "Description": "BK delegation attends World Religious Conference in Japan"},
    {"Year": 1965, "Event": "Mama's Ascension", "Description": "Mateshwari Jagdamba (Mama) passes away on June 24"},
    {"Year": 1969, "Event": "Brahma Baba's Ascension", "Description": "Dada Lekhraj passes away on January 18, Dadi Prakashmani becomes Administrative Head"},
    {"Year": 1971, "Event": "International Expansion", "Description": "First foreign center established in London, UK"},
    {"Year": 1980, "Event": "UN Affiliation", "Description": "Brahma Kumaris affiliated with UN Department of Public Information"},
    {"Year": 1983, "Event": "UN Consultative Status", "Description": "Achieved consultative status with UN Economic and Social Council"},
    {"Year": 1987, "Event": "UN Peace Messenger Award", "Description": "Dadi Prakashmani receives Peace Messenger award from UN"},
    {"Year": 2007, "Event": "Dadi Prakashmani's Ascension", "Description": "Dadi Prakashmani passes away, Dadi Janki becomes Administrative Head"},
    {"Year": 2020, "Event": "Dadi Janki's Ascension", "Description": "Dadi Janki passes away at age 104, Dadi Hridaymohini becomes Administrative Head"},
    {"Year": 2021, "Event": "Dadi Hridaymohini's Ascension", "Description": "Dadi Hridaymohini passes away, Dadi Ratanmohini becomes Administrative Head"},
    {"Year": 2025, "Event": "Current Leadership", "Description": "BK Mohini Panjabi (Mohini Didi) becomes Administrative Head after Dadi Ratanmohini's ascension in April"}
]

# Create DataFrame for timeline
timeline_df = pd.DataFrame(timeline_data)
timeline_df.to_csv('brahma_kumaris_timeline.csv', index=False)

print("Timeline of Major Events:")
print(timeline_df.to_string(index=False))
print("\n" + "="*80 + "\n")

# Create hierarchy structure data
hierarchy_data = [
    {"Level": "Supreme", "Position": "Bap-Dada (God & Dada Lekhraj)", "Description": "Supreme spiritual authority through incorporation"},
    {"Level": "1", "Position": "Administrative Head", "Description": "Current: BK Mohini Panjabi (Mohini Didi)"},
    {"Level": "2", "Position": "Additional Administrative Head", "Description": "Support and successor to Administrative Head"},
    {"Level": "2", "Position": "Joint Administrative Heads (2)", "Description": "Share administrative responsibilities"},
    {"Level": "2", "Position": "Executive Directors (3)", "Description": "Assist in administration, ex-officio Secretary Generals"},
    {"Level": "3", "Position": "Management Committee", "Description": "Comprises all Level 1-2 positions, forms core leadership"},
    {"Level": "4", "Position": "Council of International Coordinators (CIC)", "Description": "7 permanent members + 6 Regional Coordinators + up to 8 additional members"},
    {"Level": "5", "Position": "Regional Coordinators (6)", "Description": "Head different regions globally"},
    {"Level": "6", "Position": "National Coordinators/Teams", "Description": "Coordinate activities within specific countries"},
    {"Level": "7", "Position": "Zonal Directors (India)", "Description": "Head zones within India"},
    {"Level": "7", "Position": "Regional Directors (International)", "Description": "Head regions outside India"},
    {"Level": "8", "Position": "Sub-Directors", "Description": "Head smaller administrative units as needed"},
    {"Level": "9", "Position": "Center Coordinators", "Description": "Lead individual centers, immediate managers for most members"},
    {"Level": "10", "Position": "Members/Students", "Description": "All BK members belong to specific local centers"}
]

hierarchy_df = pd.DataFrame(hierarchy_data)
hierarchy_df.to_csv('brahma_kumaris_hierarchy.csv', index=False)

print("Organizational Hierarchy Structure:")
print(hierarchy_df.to_string(index=False))
print("\n" + "="*80 + "\n")

# Create leadership succession data
leadership_data = [
    {"Period": "1936-1965", "Leader": "Mateshwari Jagdamba (Mama)", "Title": "First Administrative Head", "Notes": "Young woman appointed by Brahma Baba"},
    {"Period": "1965-1969", "Leader": "Dadi Prakashmani & Didi Manmohini", "Title": "Joint Administrative Heads", "Notes": "Shared leadership after Mama's ascension"},
    {"Period": "1969-2007", "Leader": "Dadi Prakashmani", "Title": "Administrative Head", "Notes": "Expanded organization to 120+ countries"},
    {"Period": "2007-2020", "Leader": "Dadi Janki", "Title": "Administrative Head", "Notes": "Based in London for 40+ years, lived to 104"},
    {"Period": "2020-2021", "Leader": "Dadi Hridaymohini", "Title": "Administrative Head", "Notes": "Brief tenure"},
    {"Period": "2021-2025", "Leader": "Dadi Ratanmohini", "Title": "Administrative Head", "Notes": "Passed away April 2025 at age 101"},
    {"Period": "2025-Present", "Leader": "BK Mohini Panjabi", "Title": "Administrative Head", "Notes": "Sixth female leader, former Regional Coordinator for Americas"}
]

leadership_df = pd.DataFrame(leadership_data)
leadership_df.to_csv('brahma_kumaris_leadership.csv', index=False)

print("Leadership Succession:")
print(leadership_df.to_string(index=False))
print("\n" + "="*80 + "\n")

# Create current statistics
stats_data = [
    {"Metric": "Countries", "Count": "110+", "Notes": "Presence across 5 continents"},
    {"Metric": "Centers (India)", "Count": "5,500+", "Notes": "Across 35 states and union territories"},
    {"Metric": "Centers (Global)", "Count": "4,500+", "Notes": "International centers"},
    {"Metric": "Total Centers", "Count": "10,000+", "Notes": "Worldwide meditation centers"},
    {"Metric": "Students", "Count": "1,000,000+", "Notes": "Active practitioners globally"},
    {"Metric": "UN Status Since", "Count": "1980", "Notes": "NGO with consultative status since 1983"},
    {"Metric": "Headquarters", "Count": "Mount Abu", "Notes": "Rajasthan, India - since 1950"}
]

stats_df = pd.DataFrame(stats_data)
stats_df.to_csv('brahma_kumaris_statistics.csv', index=False)

print("Current Organization Statistics:")
print(stats_df.to_string(index=False))