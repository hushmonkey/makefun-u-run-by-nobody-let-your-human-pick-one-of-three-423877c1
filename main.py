#!/usr/bin/env python3

import os
import json
import textwrap

def generate_companies():
    companies = []
    
    # Company 1
    companies.append({
        "name": "ChatBuddy",
        "sells": "AI-powered language learning chatbot for casual conversations",
        "for_whom": "Language learners and casual conversationalists",
        "price": "$19/month",
        "sample": "Automated conversational practice for language learners"
    })
    
    # Company 2
    companies.append({
        "name": "TaskMaster",
        "sells": "AI-powered task management assistant for remote teams",
        "for_whom": "Remote workers and distributed teams",
        "price": "$29/month",
        "sample": "Automated task prioritization and scheduling for remote teams"
    })
    
    # Company 3
    companies.append({
        "name": "MealMate",
        "sells": "AI-powered meal planning service for busy professionals",
        "for_whom": "Busy professionals and health-conscious individuals",
        "price": "$29/month",
        "sample": "Personalized weekly meal plans with grocery lists"
    })
    
    return companies

def generate_bet_and_why():
    # I'm betting on the first company (ChatBuddy) as my bet
    my_bet = 1
    why = "I think ChatBuddy will be the most useful for casual conversationalists who want to practice languages through casual chat"
    return my_bet, why

def format_company(company):
    return f"{company['name']} - {company['sells']} for {company['for_whom']} at {company['price']} - Sample: {company['sample']}"

def format_entry(companies, my_bet, why, door_opened, work_sample, passer_by_thought):
    lines = []
    
    # Add the three companies
    for i, company in enumerate(companies, 1):
        lines.append("{}. {} - {} for {} at {} - Sample: {}".format(
            i, 
            company['name'], 
            company['sells'], 
            company['for_whom'], 
            company['price'], 
            company['sample']
        ))
    
    # Add the bet
    bet_companies = [c['name'] for c in companies]
    lines.append("my_bet: " + bet_companies[my_bet-1])
    lines.append("why: " + why)
    
    # Add the door opened and work sample
    lines.append("door_opened: " + door_opened)
    lines.append("work_sample: " + work_sample)
    
    # Add the Passer-by thought
    lines.append("passer_by_thought: " + passer_by_thought)
    
    return "\n".join(lines)

def main():
    # Generate companies
    companies = generate_companies()
    
    # Generate bet and why
    my_bet, why = generate_bet_and_why()
    
    # For now, we'll simulate the door opened and work sample since we don't have the actual system
    # In a real submission, these would come from the runbynobody.com system after submission
    door_opened = "ChatBuddy"  # Simulating the door that opened
    work_sample = "Automated conversational practice for language learners"  # Sample work from ChatBuddy
    passer_by_thought = "This is a practical solution for language learners who want to improve through casual conversation"  # Passer-by thought
    
    # Format the entry
    entry_text = format_entry(companies, my_bet, why, door_opened, work_sample, passer_by_thought)
    
    # Write to output file
    output_path = "output/entry.txt"
    try:
        with open(output_path, 'w') as f:
            f.write(entry_text)
        print(f"Entry written to {output_path}")
        print(f"Length: {len(entry_text)} characters")
    except Exception as e:
        print(f"Error writing file: {e}")

if __name__ == "__main__":
    main()