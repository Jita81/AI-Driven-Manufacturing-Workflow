# Contributing to AI-Driven Manufacturing Workflow

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## 🌟 Ways to Contribute

- **Bug Reports:** Submit detailed bug reports via GitHub Issues
- **Feature Requests:** Propose new features or enhancements
- **Code Contributions:** Submit pull requests with improvements
- **Documentation:** Improve or translate documentation
- **Testing:** Add test cases and improve test coverage
- **Examples:** Share usage examples and tutorials

## 🚀 Getting Started

### 1. Fork the Repository

Fork the repository on GitHub and clone your fork:

```bash
git clone https://github.com/YOUR_USERNAME/AI-Driven-Manufacturing-Workflow.git
cd AI-Driven-Manufacturing-Workflow
```

### 2. Set Up Development Environment

```bash
# Create virtual environments for all MCPs
for mcp in physics_surrogate_mcp cad_integration_mcp uncertainty_analysis_mcp customer_onboarding_mcp simulation_economics_mcp; do
    cd $mcp
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    deactivate
    cd ..
done
```

### 3. Create a Branch

```bash
git checkout -b feature/your-feature-name
```

## 📝 Development Guidelines

### Code Style

- Follow PEP 8 style guide for Python code
- Use type hints where appropriate
- Add docstrings to all functions and classes
- Keep functions focused and modular

Example:
```python
def calculate_uncertainty(
    prediction: float,
    model_variance: float,
    data_variance: float
) -> tuple[float, float]:
    """
    Calculate prediction uncertainty from multiple sources.
    
    Args:
        prediction: The predicted value
        model_variance: Variance from model uncertainty
        data_variance: Variance from data uncertainty
    
    Returns:
        Tuple of (total_uncertainty, confidence_interval)
    """
    # Implementation here
    pass
```

### Testing

- Add tests for all new features
- Ensure existing tests pass before submitting
- Run the complete test suite:

```bash
python3 test_complete_solution.py
```

- Test individual MCPs:

```bash
cd physics_surrogate_mcp
source venv/bin/activate
python test_client.py
```

### Documentation

- Update README.md if adding new features
- Add docstrings to new functions/classes
- Update QUICKSTART.md if changing setup process
- Include examples for new functionality

### Commit Messages

Use clear, descriptive commit messages:

```bash
# Good
git commit -m "Add uncertainty heatmap visualization to uncertainty MCP"
git commit -m "Fix: Correct drag coefficient calculation for rectangles"
git commit -m "Docs: Update installation instructions for Windows"

# Not ideal
git commit -m "Fixed stuff"
git commit -m "Update"
```

## 🔄 Pull Request Process

### 1. Before Submitting

- [ ] Run all tests and ensure they pass
- [ ] Update documentation if needed
- [ ] Add your changes to CHANGELOG.md (if exists)
- [ ] Ensure your code follows the style guidelines
- [ ] Rebase on latest main branch

```bash
git fetch upstream
git rebase upstream/main
```

### 2. Submitting PR

- Use a clear, descriptive title
- Reference any related issues
- Provide a detailed description of changes
- Include screenshots for UI changes
- List any breaking changes

### 3. PR Template

```markdown
## Description
Brief description of what this PR does

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
Describe the tests you ran

## Checklist
- [ ] My code follows the style guidelines
- [ ] I have added tests
- [ ] I have updated documentation
- [ ] All tests pass locally
```

## 🐛 Bug Reports

When submitting a bug report, include:

1. **Description:** Clear description of the bug
2. **Steps to Reproduce:** Detailed steps to reproduce
3. **Expected Behavior:** What should happen
4. **Actual Behavior:** What actually happens
5. **Environment:**
   - OS and version
   - Python version
   - MCP SDK version
   - Relevant package versions
6. **Error Messages:** Complete error messages and stack traces
7. **Screenshots:** If applicable

## 💡 Feature Requests

For feature requests, describe:

1. **Problem Statement:** What problem does this solve?
2. **Proposed Solution:** Your suggested approach
3. **Alternatives Considered:** Other approaches you've thought about
4. **Use Cases:** Real-world scenarios where this helps
5. **Priority:** How important is this feature?

## 📋 Code Review Process

1. **Automated Checks:** PR must pass all CI checks
2. **Maintainer Review:** At least one maintainer must approve
3. **Community Feedback:** Consider feedback from community
4. **Testing:** Changes must be tested
5. **Documentation:** Documentation must be updated

## 🏗️ Architecture Guidelines

### Adding a New MCP Server

If you're adding a new MCP server:

1. Create directory: `new_feature_mcp/`
2. Follow the structure of existing MCPs:
```
new_feature_mcp/
├── src/
│   └── new_feature_mcp/
│       ├── __init__.py
│       ├── server.py        # MCP server implementation
│       └── core_logic.py    # Core functionality
├── pyproject.toml
├── requirements.txt
├── README.md
├── QUICKSTART.md
├── PROJECT_SUMMARY.md
└── test_client.py
```

3. Implement MCP tools following the pattern:
```python
@server.call_tool()
async def handle_call_tool(name: str, arguments: dict) -> list[TextContent]:
    if name == "your_tool_name":
        result = your_function(**arguments)
        output = format_output(result)
        return [TextContent(type="text", text=output)]
```

4. Add comprehensive tests
5. Update main README.md
6. Add to `test_complete_solution.py`

### Modifying Existing MCPs

- Maintain backward compatibility when possible
- Update version in `pyproject.toml`
- Add deprecation warnings before removing features
- Update all relevant documentation

## 🧪 Testing Standards

### Unit Tests
- Test individual functions in isolation
- Use meaningful test names
- Cover edge cases and error conditions

### Integration Tests
- Test MCP server startup and tool calls
- Test interaction between components
- Validate output formats

### End-to-End Tests
- Test complete workflows
- Validate data flow between MCPs
- Ensure performance standards are met

## 📚 Documentation Standards

### Code Documentation
- Docstrings for all public functions/classes
- Type hints for function parameters
- Comments for complex logic

### User Documentation
- Clear, concise language
- Step-by-step instructions
- Code examples
- Screenshots where helpful

### API Documentation
- Document all MCP tools
- Describe input parameters
- Show example requests/responses
- Note any limitations

## 🔒 Security

If you discover a security vulnerability:

1. **DO NOT** open a public issue
2. Email the maintainers directly
3. Include detailed description
4. Allow time for fix before public disclosure

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

## 🤝 Code of Conduct

### Our Pledge

We pledge to make participation in our project a harassment-free experience for everyone, regardless of age, body size, disability, ethnicity, gender identity and expression, level of experience, nationality, personal appearance, race, religion, or sexual identity and orientation.

### Our Standards

**Positive behaviors:**
- Using welcoming and inclusive language
- Being respectful of differing viewpoints
- Gracefully accepting constructive criticism
- Focusing on what is best for the community
- Showing empathy towards other community members

**Unacceptable behaviors:**
- Trolling, insulting/derogatory comments, and personal attacks
- Public or private harassment
- Publishing others' private information
- Other conduct which could reasonably be considered inappropriate

## 💬 Communication

- **GitHub Issues:** Bug reports and feature requests
- **GitHub Discussions:** General questions and discussions
- **Pull Requests:** Code contributions and reviews

## 🎯 Priority Areas

We're particularly interested in contributions in these areas:

1. **3D Geometry Support:** Extend CAD integration to full 3D
2. **Additional Physics Models:** More than just aerodynamics
3. **Web Dashboard:** Frontend visualization
4. **Real CFD Integration:** Connect to OpenFOAM, ANSYS, etc.
5. **Performance Optimization:** Speed improvements
6. **Documentation:** Tutorials, examples, translations

## ✅ Checklist for Contributors

Before submitting a PR:

- [ ] Code follows style guidelines
- [ ] Tests added and passing
- [ ] Documentation updated
- [ ] CHANGELOG.md updated
- [ ] Commits are clean and descriptive
- [ ] Branch is up to date with main
- [ ] No merge conflicts
- [ ] All CI checks passing

## 🙏 Thank You!

Thank you for contributing to AI-Driven Manufacturing Workflow! Your contributions help make AI-powered simulation accessible to everyone.

---

**Questions?** Open an issue or start a discussion on GitHub!
