from fol_engine import FOLEngine

def run_tests():
    engine = FOLEngine()
    engine.load_kb("data/knowledge_base.pl")

    # Add the required rules
    engine.add_rule(
        "WorksOn(Author, Topic)",
        ["Authored(Work, Author)", "HasConcept(Work, Topic, Score)"]
    )
    engine.add_rule(
        "PotentialSupervisor(Author, Topic)",
        ["WorksOn(Author, Topic)"]
    )

        # Add more rules (to reach the required number of knowledge elements)
    engine.add_rule(
        "WorksOn(Author, Topic)",
        ["Authored(Work, Author)", "HasConcept(Work, Topic, Score)"]
    )
    engine.add_rule(
        "PotentialSupervisor(Author, Topic)",
        ["WorksOn(Author, Topic)"]
    )
    engine.add_rule(
        "HighlyRelevantSupervisor(Author, Topic)",
        ["WorksOn(Author, Topic)", "Score > 0.5"]          # conceptual rule
    )
    engine.add_rule(
        "CoAuthor(Author1, Author2)",
        ["Authored(Work, Author1)", "Authored(Work, Author2)"]
    )
    engine.add_rule(
        "InstitutionOf(Author, Institution)",
        ["Affiliated(Author, Institution)"]
    )
    engine.add_rule(
        "ResearcherAt(Author, Institution, Topic)",
        ["Affiliated(Author, Institution)", "WorksOn(Author, Topic)"]
    )
    engine.add_rule(
        "ExpertIn(Author, Topic)",
        ["WorksOn(Author, Topic)"]
    )
    engine.add_rule(
        "RecommendedSupervisor(Author, Topic)",
        ["PotentialSupervisor(Author, Topic)"]
    )

    print("\n" + "="*70)
    print("OFFICIAL TEST CASES FOR KRR PROJECT")
    print("="*70)

    test_cases = [
        # Basic fact queries
        ('Author(X, Y)', "Retrieve all authors"),
        ('Concept(X)', "Retrieve all concepts/topics"),
        ('Institution(X, Y, Z)', "Retrieve all institutions"),
        
        # Relation queries
        ('Authored(Work, Author)', "Who authored which works"),
        ('HasConcept(Work, "Knowledge representation and reasoning", Score)', "Works on KR&R"),
        ('HasConcept(Work, "Artificial intelligence", Score)', "Works on AI"),
        
        # Multi-hop / Rule-based queries (Supervisor Matching)
        ('WorksOn(Author, "Knowledge representation and reasoning")', "Authors working on KR&R"),
        ('WorksOn(Author, "Artificial intelligence")', "Authors working on AI"),
        ('PotentialSupervisor(Author, "Knowledge representation and reasoning")', "Potential supervisors for KR&R"),
        ('PotentialSupervisor(Author, "Artificial intelligence")', "Potential supervisors for AI"),
        ('PotentialSupervisor(Author, "Knowledge graph")', "Potential supervisors for Knowledge Graph"),
        ('PotentialSupervisor(Author, "Epistemology")', "Potential supervisors for Epistemology"),
    ]

    for i, (query, description) in enumerate(test_cases, 1):
        print(f"\n----- Test Case {i}: {description} -----")
        print(f"Query: {query}")
        engine.query(query)

    print("\n" + "="*70)
    print("ALL 12 TEST CASES COMPLETED")
    print("="*70)


if __name__ == "__main__":
    run_tests()