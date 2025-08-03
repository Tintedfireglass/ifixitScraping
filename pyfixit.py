import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.ifixit.com"

# Step 1: Get the list of iPhone X issues
def get_iphone_x_issues():
    url = f"{BASE_URL}/Troubleshooting/iPhone_X"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    issue_links = soup.select("a.chakra-linkbox__overlay")
    issues = []
    for link in issue_links:
        title = link.text.strip()
        href = link['href']
        full_url = href if href.startswith("http") else BASE_URL + href
        issues.append({"title": title, "url": full_url})

    return issues

# Step 2: Extract steps from the selected issue page
def get_issue_solution(issue_url):
    response = requests.get(issue_url)
    soup = BeautifulSoup(response.text, "html.parser")

    steps = []

    # Main structured content container
    content_divs = soup.select('div[class*="markdown"]')
    for div in content_divs:
        for el in div.find_all(["p", "li", "h3", "h4"]):
            text = el.get_text(strip=True)
            if text and len(text) > 25:
                steps.append(text)

    # Fallback: all <p> elements if no structured content found
    if not steps:
        for tag in soup.find_all("p"):
            text = tag.get_text(strip=True)
            if text and len(text) > 20:
                steps.append(text)

    return steps if steps else ["No detailed steps found."]

# Step 3: Command-line interface
def main():
    print("🔧 iPhone X Repair Troubleshooter\n")

    issues = get_iphone_x_issues()
    if not issues:
        print("Could not fetch issues.")
        return

    for idx, issue in enumerate(issues):
        print(f"[{idx+1}] {issue['title']}")

    try:
        choice = int(input("\nEnter issue number: ")) - 1
        if choice < 0 or choice >= len(issues):
            raise ValueError

        print(f"\n🛠️ Fix for: {issues[choice]['title']}\n")
        steps = get_issue_solution(issues[choice]['url'])

        for s in steps:
            print(f"- {s}")

    except ValueError:
        print("Invalid choice.")

if __name__ == "__main__":
    main()
