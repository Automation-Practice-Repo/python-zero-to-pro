cat << 'EOF' > README.md
# Python: Zero to Pro Roadmap

Tracking my 5-stage journey to mastering Python with modern tooling (`uv`, `ruff`, `pytest`).

## Progress Tracker

### Stage 1: Foundations & Core Syntax (Weeks 1–3)
- [*] Environment setup (Python 3.15 + `uv`)
- [ ] Control flow, data structures & comprehensions
- [ ] Functions, scope, `pathlib`, error handling
- [ ] **Milestone:** CLI Expense Tracker (`01-foundations/`)

### Stage 2: Intermediate Python & OOP (Weeks 4–7)
- [ ] OOP, `@dataclass`, dunder methods
- [ ] Generators, decorators, context managers
- [ ] REST APIs (`httpx`) & SQLite
- [ ] **Milestone:** API-Powered CLI Dashboard (`02-intermediate-oop/`)

### Stage 3: Engineering & Tooling (Weeks 8–12)
- [ ] `pyproject.toml`, static typing (`mypy`/`ty`), `ruff`
- [ ] Unit/integration testing with `pytest`
- [ ] Logging, `.env` config, GitHub Actions CI
- [ ] **Milestone:** Tested & Typed Python Package (`03-engineering-tooling/`)

### Stage 4: Advanced & Internals (Months 4–5)
- [ ] `asyncio`, threading vs. multiprocessing
- [ ] Memory internals, profiling & design patterns
- [ ] **Milestone:** High-Concurrency Async Processor (`04-advanced-internals/`)

### Stage 5: Production Specialization (Month 6+)
- [ ] Chosen Track: Backend / SDET Automation / Data & AI
- [ ] Docker & Cloud Deployment
- [ ] **Milestone:** Deployed Production App (`05-production-specialization/`)
EOF
