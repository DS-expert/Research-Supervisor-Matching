# Research Supervisor Matching using First-Order Logic
## KRR Project Report

### 1. Introduction
- Project Title: Research Supervisor Matching using First-Order Logic
- Objective: Represent scholarly entities from OpenAlex as a knowledge base using First-Order Logic and answer multi-hop queries about authors, topics, and potential research supervisors.

### 2. Dataset Preparation
- Source: OpenAlex API (https://api.openalex.org)
- Query used: "knowledge representation OR first-order logic OR knowledge graph"
- Number of works collected: 25
- Data cleaned and stored in: `data/work_data.json`
- Knowledge Base generated in: `data/knowledge_base.pl`
- Total facts generated: 437
- Unique Authors: 41
- Unique Institutions: 22
- Unique Concepts: 101

### 3. Knowledge Representation
#### Predicates used:
- Work(Id, Title, Year)
- Author(Id, Name)
- Institution(Id, Name, Country)
- Authored(WorkId, AuthorId)
- Affiliated(AuthorId, InstitutionId)
- Concept(Name)
- HasConcept(WorkId, ConceptName, Score)

#### Rules defined:
1. WorksOn(Author, Topic) :- Authored(Work, Author), HasConcept(Work, Topic, Score)
2. PotentialSupervisor(Author, Topic) :- WorksOn(Author, Topic)
3. HighlyRelevantSupervisor(Author, Topic) :- WorksOn(Author, Topic)
4. CoAuthor(Author1, Author2) :- Authored(Work, Author1), Authored(Work, Author2)
5. InstitutionOf(Author, Institution) :- Affiliated(Author, Institution)
6. ResearcherAt(Author, Institution, Topic) :- Affiliated(Author, Institution), WorksOn(Author, Topic)
7. ExpertIn(Author, Topic) :- WorksOn(Author, Topic)
8. RecommendedSupervisor(Author, Topic) :- PotentialSupervisor(Author, Topic)

### 4. FOL Engine
- Implemented in Python (`src/fol_engine.py`)
- Supports:
  - Fact matching
  - Variables
  - Rule application (multi-hop)
  - Proof traces

### 5. Test Cases
- Total test cases executed: 12
- Types:
  - Basic fact retrieval
  - Relational queries
  - Multi-hop supervisor matching queries
- All test cases produce proof traces

### 6. Sample Results
(You will paste 2–3 important query outputs here later)

### 7. Challenges Faced
- OpenAlex API rate limiting / authentication
- Designing a simple but working FOL reasoner
- Handling multi-hop queries and proof traces

### 8. Conclusion
The project successfully demonstrates the use of First-Order Logic for representing scholarly knowledge and performing multi-hop reasoning for research supervisor matching.

### 9. Future Improvements
- Full resolution algorithm (unification + backward chaining)
- Score threshold filtering
- Larger dataset
- Web interface