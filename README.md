1.KNOWLEDGE_BASE: The central dictionary holding all rules, keywords, and responses.

2.get_chatbot_response(user_input): The function containing the matching logic, which standardizes input and iterates through the defined rules.

3.run_chatbot(): Manages the main interactive loop and handles console display using clear_output.

Rule-Based Logic: The chatbot operates on a strict KNOWLEDGE_BASE dictionary, defining keywords and corresponding static responses.
Targeted Domain: Focuses on three common customer issues (Wi-Fi, Printer, Login) for effective problem resolution within its scope.
Colab Optimized: Uses IPython.display.clear_output for a clean, continuous conversation in environments like Google Colab or Jupyter Notebooks.
Keyword Matching: Uses basic string tokenization and matching to identify the user's intent
