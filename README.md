# LightTaxes -- AI Modular Tax Agent System (TY2024)

## Overview

This project implements a simplified version of the architecture
described in the paper **"Perfecting Tax Returns Like Code"**, where tax
preparation is modeled as a **codebase-style modular system**.

Instead of treating tax preparation as a single monolithic computation,
each IRS form or schedule is implemented as an **independent agent**
with well-defined inputs and outputs.

The system demonstrates:

-   Modular form-agent architecture
-   LLM-assisted reasoning for execution planning
-   Deterministic tax calculations
-   Dependency-aware execution of tax forms
-   Extensible system design

The implementation focuses on **Form 1040 and related schedules**,
computing a valid end-to-end tax result from structured input.

------------------------------------------------------------------------

# Approach & Problem Decomposition

The assignment paper proposes treating the U.S. tax system like a
**codebase with modules and dependencies**.

I broke the problem into five main components:

### 1. Planner (LLM Layer)

A Gemini-based planner determines **which Form 1040 lines must be
computed and in what order**.

The LLM is used only for reasoning and planning.

It does **not perform any numeric calculations**, which prevents
hallucinated financial results.

------------------------------------------------------------------------

### 2. Form Agents

Each IRS form or schedule is implemented as an independent agent.

Agents: - Accept typed inputs - Compute form-specific fields - Output
lines consumed by downstream forms

Implemented agents:

-   **Form1040Agent** -- Main tax return
-   **Schedule1Agent** -- Additional income & adjustments
-   **ScheduleBAgent** -- Interest and dividend income

This satisfies the requirement to implement at least **three form
agents**.

------------------------------------------------------------------------

### 3. Deterministic Calculation Engine

All numeric calculations are implemented using deterministic Python
logic.

Examples:

-   Total income
-   Adjusted Gross Income (AGI)
-   Taxable income
-   Tax computation

This ensures correctness and reproducibility.

------------------------------------------------------------------------

### 4. Dependency-Aware Execution

Tax forms have dependencies.

Example:

    Schedule B → Form 1040 (lines 2b, 3b)
    Schedule 1 → Form 1040 (lines 8, 10)

A custom executor ensures that dependencies are resolved before
computing derived values.

------------------------------------------------------------------------

### 5. Deterministic Helper Tools

Two helper tools were implemented:

-   Standard Deduction Lookup
-   TY2024 Tax Table Lookup

These tools are implemented as **pure functions**, as recommended in the
paper.

------------------------------------------------------------------------

# Architecture Overview

    Taxpayer Input (input.json)
                │
                ▼
          LLM Planner
          (Gemini API)
                │
                ▼
         Execution Plan
                │
                ▼
       Form / Schedule Agents
     ┌──────────┬──────────┬──────────┐
     │Schedule B│Schedule 1│ Form1040 │
     └──────────┴──────────┴──────────┘
                │
                ▼
     Deterministic Calculation Engine
                │
                ▼
          Tax Table Lookup
                │
                ▼
           Final Output
           (result.json)

------------------------------------------------------------------------

# Project Structure

    lighttaxes/
    │
    ├── agents/
    │   ├── form1040Agent.py
    │   ├── schedule1Agent.py
    │   └── scheduleBAgent.py
    │
    ├── engine/
    │   ├── executor.py
    │   ├── calculationRegistory.py
    │   ├── standardDeductionEngine.py
    │   └── taxTableEngine.py
    │
    ├── llm/
    │   ├── geminiLLM.py
    │   └── planner.py
    │
    ├── data/
    │   ├── input.json
    │   └── 2024_tax_table_single.json
    │
    ├── output/
    │   └── result.json
    │
    ├── generate_tax_table.py
    ├── main.py
    └── README.md

------------------------------------------------------------------------

# Key Design Decisions & Tradeoffs

## Decision 1 -- LLM for Planning Only

The LLM is used to determine **execution order and relevant lines**.

All tax calculations remain deterministic.

This prevents hallucinations and maintains auditability.

------------------------------------------------------------------------

## Decision 2 -- Avoid Runtime PDF Tax Table Parsing

The IRS tax table PDF uses complex multi-column layouts which are
difficult to parse reliably.

Instead:

-   IRS bracket rules were used
-   A structured JSON tax table was generated
-   The runtime system performs deterministic lookups

This improves reliability and simplifies the engine.

------------------------------------------------------------------------

## Decision 3 -- Dependency Resolution in the Executor

Rather than trusting the LLM's execution order completely, the executor
enforces dependencies programmatically.

This ensures correct computation even if the planner output is
imperfect.

------------------------------------------------------------------------

# What Worked Well

-   Modular agent architecture
-   Deterministic tax calculations
-   Clean separation between reasoning and computation
-   Extensible system structure

The architecture allows adding additional forms without rewriting the
core engine.

------------------------------------------------------------------------

# What Didn't Work / Challenges

### IRS Tax Table Parsing

Initially, I attempted to parse the IRS tax table directly from PDF
instructions.

However, the PDF layout contains multi-column structures that break text
extraction.

This approach proved unreliable and was replaced with a deterministic
JSON-based lookup.

------------------------------------------------------------------------

# Future Improvements

## If I Had 1 More Week

-   Add Schedule C
-   Add Schedule SE
-   Support multiple filing statuses
-   Add additional TaxCalcBench test cases

------------------------------------------------------------------------

## If I Had 1 More Month

-   Implement verifier agents
-   Add IRS XML output generation
-   Build a dynamic form dependency graph

------------------------------------------------------------------------

## If I Had 3 Months

-   Implement full TaxCalcBench support
-   Build a verifier swarm architecture
-   Implement capital gains worksheets
-   Add full PDF form generation
-   Add multi-year tax support

------------------------------------------------------------------------

# Setup Instructions

## 1. Create Virtual Environment

    python -m venv venv
    venv\Scripts\activate

------------------------------------------------------------------------

## 2. Install Dependencies

    pip install google-genai PyMuPDF

------------------------------------------------------------------------

## 3. Set Gemini API Key

    set GEMINI_API_KEY=YOUR_API_KEY

------------------------------------------------------------------------

## 4. Generate Tax Table

Run once:

    python generate_tax_table.py

------------------------------------------------------------------------

## 5. Run the System

    python main.py

------------------------------------------------------------------------

# End-to-End Example Run

### Input (`input.json`)

    {
      "wages": 60000,
      "taxable_interest": 500,
      "ordinary_dividends": 1000,
      "filing_status": "single"
    }

------------------------------------------------------------------------

### Output (`output/result.json`)

    {
      "line1z": 60000,
      "line2b": 500,
      "line3b": 1000,
      "line9": 61500,
      "line11": 61500,
      "line12": 14600,
      "line13": 0,
      "line14": 14600,
      "line15": 46900,
      "line16": 5626
    }

This demonstrates the complete pipeline:

    input.json → tax engine → computed Form 1040 values

------------------------------------------------------------------------

# Conclusion

This implementation demonstrates a simplified but functional version of
the **codebase-style tax agent architecture** described in the paper.

Key principles implemented:

-   Modular form agents
-   Deterministic financial computation
-   Controlled LLM integration
-   Dependency-aware execution

The system is intentionally designed to be **extensible**, allowing
additional forms and verification layers to be added without changing
the core architecture.
