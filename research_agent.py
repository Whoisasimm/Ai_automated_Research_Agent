"""🔍 Research Agent - Your AI Investigative Journalist!

This example shows how to create a sophisticated research agent that combines
web search capabilities with professional journalistic writing skills. The agent performs
comprehensive research using multiple sources, fact-checks information, and delivers
well-structured, NYT-style articles on any topic.

Key capabilities:
- Advanced web search across multiple sources
- Content extraction and analysis
- Cross-reference verification
- Professional journalistic writing
- Balanced and objective reporting
- Interactive mode with custom queries
- Export to markdown files
- Configuration management

Example prompts to try:
- "Analyze the impact of AI on healthcare delivery and patient outcomes"
- "Report on the latest breakthroughs in quantum computing"
- "Investigate the global transition to renewable energy sources"
- "Explore the evolution of cybersecurity threats and defenses"
- "Research the development of autonomous vehicle technology"

Dependencies: `pip install openai ddgs newspaper4k lxml_html_clean agno python-dotenv`
"""

import os
import sys
from textwrap import dedent
from pathlib import Path
from datetime import datetime
from getpass import getpass

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("💡 Tip: Install python-dotenv for .env file support: pip install python-dotenv")

from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agno.models.openai import OpenAIChat
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.newspaper4k import Newspaper4kTools


def get_api_key():
    """Get OpenAI API key from environment or user input."""
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        print("\n⚠️  OPENAI_API_KEY not found in environment variables.")
        print("\n📝 You can set it in one of these ways:")
        print("   1. Create a .env file with: OPENAI_API_KEY=your-key-here")
        print("   2. Set environment variable: $env:OPENAI_API_KEY='your-key-here'")
        print("   3. Enter it now (input will be hidden)\n")
        
        api_key = getpass("Enter your OpenAI API key: ").strip()
        
        if not api_key:
            print("\n❌ No API key provided. Exiting...")
            sys.exit(1)
        
        # Optionally save to .env file
        save = input("\n💾 Save to .env file for future use? (y/n): ").lower().strip()
        if save == 'y':
            try:
                with open('.env', 'a') as f:
                    f.write(f"\nOPENAI_API_KEY={api_key}\n")
                print("✅ API key saved to .env file")
            except Exception as e:
                print(f"⚠️  Could not save to .env: {e}")
    
    return api_key


def save_report(content: str, topic: str, output_dir: str = "reports"):
    """Save research report to a markdown file."""
    try:
        Path(output_dir).mkdir(exist_ok=True)
        
        # Create filename from topic
        filename = "".join(c if c.isalnum() or c in (' ', '-', '_') else '_' for c in topic)
        filename = "_".join(filename.split()[:10])  # Limit length
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = Path(output_dir) / f"{filename}_{timestamp}.md"
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"\n💾 Report saved to: {filepath.absolute()}")
        return str(filepath)
    except Exception as e:
        print(f"\n⚠️  Could not save report: {e}")
        return None


def create_research_agent(api_key: str, model: str = "gpt-4o", debug: bool = False):
    """Create and configure the research agent."""
    return Agent(
        model=OpenAIChat(id=model, api_key=api_key),
        tools=[DuckDuckGoTools(), Newspaper4kTools()],
        description=dedent("""\
            You are an elite investigative journalist with decades of experience at the New York Times.
            Your expertise encompasses: 📰

            - Deep investigative research and analysis
            - Meticulous fact-checking and source verification
            - Compelling narrative construction
            - Data-driven reporting and visualization
            - Expert interview synthesis
            - Trend analysis and future predictions
            - Complex topic simplification
            - Ethical journalism practices
            - Balanced perspective presentation
            - Global context integration\
        """),
        instructions=dedent("""\
            1. Research Phase 🔍
               - Search for 10+ authoritative sources on the topic
               - Prioritize recent publications and expert opinions
               - Identify key stakeholders and perspectives

            2. Analysis Phase 📊
               - Extract and verify critical information
               - Cross-reference facts across multiple sources
               - Identify emerging patterns and trends
               - Evaluate conflicting viewpoints

            3. Writing Phase ✍️
               - Craft an attention-grabbing headline
               - Structure content in NYT style
               - Include relevant quotes and statistics
               - Maintain objectivity and balance
               - Explain complex concepts clearly

            4. Quality Control ✓
               - Verify all facts and attributions
               - Ensure narrative flow and readability
               - Add context where necessary
               - Include future implications
        """),
        expected_output=dedent("""\
            # {Compelling Headline} 📰

            ## Executive Summary
            {Concise overview of key findings and significance}

            ## Background & Context
            {Historical context and importance}
            {Current landscape overview}

            ## Key Findings
            {Main discoveries and analysis}
            {Expert insights and quotes}
            {Statistical evidence}

            ## Impact Analysis
            {Current implications}
            {Stakeholder perspectives}
            {Industry/societal effects}

            ## Future Outlook
            {Emerging trends}
            {Expert predictions}
            {Potential challenges and opportunities}

            ## Expert Insights
            {Notable quotes and analysis from industry leaders}
            {Contrasting viewpoints}

            ## Sources & Methodology
            {List of primary sources with key contributions}
            {Research methodology overview}

            ---
            Research conducted by AI Investigative Journalist
            New York Times Style Report
            Published: {current_date}
            Last Updated: {current_time}\
        """),
        db=SqliteDb(db_file="tmp/research_agent.db"),
        num_history_runs=2,
        markdown=True,
        add_datetime_to_context=True,
        add_history_to_context=True,
        max_tool_calls_from_history=5,
        debug_mode=debug,
        show_tool_calls=True,
        read_chat_history=True,
    )


def interactive_mode(agent: Agent):
    """Run agent in interactive mode."""
    print("\n" + "="*80)
    print("🔍 RESEARCH AGENT - INTERACTIVE MODE")
    print("="*80)
    print("\nCommands:")
    print("  - Type your research topic to begin")
    print("  - Type 'examples' to see example topics")
    print("  - Type 'quit' or 'exit' to end session\n")
    
    last_topic = None
    
    while True:
        try:
            user_input = input("\n🔍 Research Topic: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Thank you for using Research Agent!")
                break
            
            if user_input.lower() == 'examples':
                print("\n📚 Example Research Topics:")
                print("\n🤖 Technology & AI:")
                print("  • Analyze the current state of large language models and their societal impact")
                print("  • Investigate quantum computing breakthroughs and practical applications")
                print("  • Explore the development of brain-computer interface technologies")
                print("\n🌍 Environment & Sustainability:")
                print("  • Report on carbon capture technologies and their effectiveness")
                print("  • Investigate global renewable energy adoption and challenges")
                print("  • Analyze sustainable aviation fuel development and deployment")
                print("\n🧬 Healthcare & Biotech:")
                print("  • Explore CRISPR gene editing advances and ethical considerations")
                print("  • Analyze AI's role in drug discovery and personalized medicine")
                print("  • Research longevity science and anti-aging breakthroughs")
                print("\n💼 Business & Economy:")
                print("  • Examine the future of work and remote collaboration technologies")
                print("  • Investigate cryptocurrency regulation and institutional adoption")
                print("  • Analyze the impact of AI on job markets and workforce transformation")
                continue
            
            print("\n" + "="*80)
            print(f"📰 Researching: {user_input}")
            print("="*80 + "\n")
            
            last_topic = user_input
            agent.print_response(user_input, stream=True)
            
            print("\n" + "="*80)
            print("✅ Research Complete")
            print("="*80)
            
        except KeyboardInterrupt:
            print("\n\n👋 Session interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Please try again or type 'quit' to exit.")


def batch_mode(agent: Agent, topics: list):
    """Run agent in batch mode with multiple topics."""
    print(f"\n🚀 Starting batch research for {len(topics)} topics...\n")
    
    for i, topic in enumerate(topics, 1):
        try:
            print("\n" + "="*80)
            print(f"📰 [{i}/{len(topics)}] Researching: {topic}")
            print("="*80 + "\n")
            
            agent.print_response(topic, stream=True)
            
            print("\n" + "="*80)
            print(f"✅ Report {i}/{len(topics)} Complete")
            print("="*80)
            
        except Exception as e:
            print(f"\n❌ Error researching '{topic}': {e}")
            continue
    
    print("\n\n🎉 All research tasks completed!")


# Example usage with detailed research request
if __name__ == "__main__":
    print("\n" + "="*80)
    print("🔍 RESEARCH AGENT - AI Investigative Journalist")
    print("="*80)
    
    # Get API key
    try:
        api_key = get_api_key()
    except KeyboardInterrupt:
        print("\n\n👋 Cancelled. Goodbye!")
        sys.exit(0)
    
    # Configuration
    print("\n⚙️  Configuration:")
    model_choice = input("Select model (1=gpt-4o [default], 2=gpt-4o-mini, 3=gpt-4-turbo): ").strip()
    
    model_map = {
        "1": "gpt-4o",
        "2": "gpt-4o-mini",
        "3": "gpt-4-turbo",
        "": "gpt-4o"
    }
    model = model_map.get(model_choice, "gpt-4o")
    
    debug_mode = input("Enable debug mode? (y/n) [n]: ").lower().strip() == 'y'
    
    print(f"\n✅ Using model: {model}")
    print(f"✅ Debug mode: {'ON' if debug_mode else 'OFF'}")
    
    # Create agent
    try:
        research_agent = create_research_agent(api_key, model=model, debug=debug_mode)
        print("✅ Research agent initialized successfully")
    except Exception as e:
        print(f"\n❌ Failed to initialize agent: {e}")
        sys.exit(1)
    
    # Choose mode
    print("\n📋 Select Mode:")
    print("  1. Interactive Mode (ask questions one by one)")
    print("  2. Batch Mode (process predefined topics)")
    print("  3. Quick Single Query")
    
    mode = input("\nChoice [1]: ").strip() or "1"
    
    if mode == "1":
        interactive_mode(research_agent)
    
    elif mode == "2":
        topics = [
            "Analyze the current state and future implications of artificial intelligence regulation worldwide",
            "Research the current state of quantum computing and its practical applications",
            "Explore the latest developments in CRISPR gene editing technology",
            "Report on innovative carbon capture technologies and their effectiveness",
            "Investigate the global progress in renewable energy adoption",
            "Examine the effects of social media on democratic processes",
        ]
        
        batch_mode(research_agent, topics)
    
    elif mode == "3":
        topic = input("\n🔍 Enter your research topic: ").strip()
        if topic:
            print("\n" + "="*80)
            research_agent.print_response(topic, stream=True)
            print("\n" + "="*80)
            print("\n✅ Research Complete")
        else:
            print("\n⚠️  No topic provided")
    
    else:
        print("\n⚠️  Invalid choice. Exiting...")
    
    print("\n👋 Thank you for using Research Agent!\n")

# Advanced research topics to explore:
"""
Technology & Innovation:
1. "Investigate the development and impact of large language models in 2024"
2. "Research the current state of quantum computing and its practical applications"
3. "Analyze the evolution and future of edge computing technologies"
4. "Explore the latest advances in brain-computer interface technology"

Environmental & Sustainability:
1. "Report on innovative carbon capture technologies and their effectiveness"
2. "Investigate the global progress in renewable energy adoption"
3. "Analyze the impact of circular economy practices on global sustainability"
4. "Research the development of sustainable aviation technologies"

Healthcare & Biotechnology:
1. "Explore the latest developments in CRISPR gene editing technology"
2. "Analyze the impact of AI on drug discovery and development"
3. "Investigate the evolution of personalized medicine approaches"
4. "Research the current state of longevity science and anti-aging research"

Societal Impact:
1. "Examine the effects of social media on democratic processes"
2. "Analyze the impact of remote work on urban development"
3. "Investigate the role of blockchain in transforming financial systems"
4. "Research the evolution of digital privacy and data protection measures"
"""
