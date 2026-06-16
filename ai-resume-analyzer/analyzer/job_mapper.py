def map_job_title(job_title):

    title = job_title.lower().strip()

    # ==================================
    # FRONTEND
    # ==================================

    if any(keyword in title for keyword in [

        "frontend",
        "front end",
        "frontend engineer",
        "frontend developer",
        "react",
        "reactjs",
        "react developer",
        "ui developer",
        "ui engineer",
        "web designer",
        "web developer",
        "javascript developer"

    ]):

        return "frontend developer"

    # ==================================
    # BACKEND
    # ==================================

    if any(keyword in title for keyword in [

        "backend",
        "back end",
        "backend engineer",
        "backend developer",
        "api developer",
        "python developer",
        "django developer",
        "flask developer",
        "fastapi developer"

    ]):

        return "backend developer"

    # ==================================
    # FULL STACK
    # ==================================

    if any(keyword in title for keyword in [

        "full stack",
        "fullstack",
        "mern",
        "mean",
        "software engineer",
        "software developer",
        "application developer",
        "web application developer"

    ]):

        return "full stack developer"

    # ==================================
    # DATA ANALYST
    # ==================================

    if any(keyword in title for keyword in [

        "data analyst",
        "business analyst",
        "report analyst",
        "bi analyst",
        "power bi developer",
        "analytics specialist"

    ]):

        return "data analyst"

    # ==================================
    # DATA SCIENTIST
    # ==================================

    if any(keyword in title for keyword in [

        "data scientist",
        "research scientist",
        "analytics scientist"

    ]):

        return "data scientist"

    # ==================================
    # AI / ML
    # ==================================

    if any(keyword in title for keyword in [

        "ai engineer",
        "artificial intelligence",
        "machine learning",
        "ml engineer",
        "ml developer",
        "nlp engineer",
        "computer vision engineer",
        "deep learning engineer",
        "llm engineer",
        "generative ai",
        "prompt engineer"

    ]):

        return "ai engineer"

    # ==================================
    # DEVOPS
    # ==================================

    if any(keyword in title for keyword in [

        "devops",
        "cloud engineer",
        "aws engineer",
        "azure engineer",
        "site reliability",
        "sre engineer",
        "platform engineer",
        "infrastructure engineer"

    ]):

        return "devops engineer"

    return None