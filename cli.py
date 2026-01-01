import os

def show_file(filename, title):
    print("\n" + "=" * 50)
    print(f" {title}")
    print("=" * 50)

    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read().strip()
            print(content if content else "[Empty File]")
    else:
        print(f"[File not found: {filename}]")

    print("=" * 50 + "\n")


def cli_menu():
    while True:
        print("\nMiniLang Compiler Menu")
        print("---------------------------------")
        print("1. View Tokens")
        print("2. View Symbol Table")
        print("3. View Token Statistics")
        print("4. View Cleaned Source Code")
        print("5. View Lexical Errors")
        print("6. View Semantic Analysis")
        print("7. View Intermediate Representation (IR)")
        print("8. View Optimized IR")
        print("9. View Target Code")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == '1':
            show_file("tokens.txt", "TOKEN STREAM")

        elif choice == '2':
            show_file("symbol_table.txt", "SYMBOL TABLE")

        elif choice == '3':
            show_file("token_stats.txt", "TOKEN STATISTICS")

        elif choice == '4':
            show_file("clean_source.mini", "CLEANED SOURCE CODE")

        elif choice == '5':
            show_file("lexical_errors.txt", "LEXICAL ERRORS")

        elif choice == '6':
            show_file("semantic_analysis.txt", "SEMANTIC ANALYSIS REPORT")

        elif choice == '7':
            show_file("ir.txt", "INTERMEDIATE REPRESENTATION (IR)")

        elif choice == '8':
            show_file("optimized_ir.txt", "OPTIMIZED IR")

        elif choice == '9':
            show_file("target_code.txt", "TARGET CODE")

        elif choice == '0':
            print("Exiting MiniLang Compiler ✅")
            break

        else:
            print("❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    cli_menu()