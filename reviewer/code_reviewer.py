from reviewer.git_utils import get_diff
from reviewer.gemini_client import review_code
from reviewer.report_generator import save_html_report
from reviewer.project_reader import read_zip
from reviewer.github_reader import read_github_repo

class CodeReviewer:

    def review_git(self):
        diff = get_diff()

        if diff is None:
            raise Exception("Not inside a Git repository.")

        return review_code(diff)

    def review_text(self, code):
        return review_code(code)

    def save_report(self, review):
        return save_html_report(review)
    
    def review_zip(self, zip_file):
        code = read_zip(zip_file)
        review = review_code(code)
        return review
    
    def review_github(self, repo_url):

        code, files = read_github_repo(repo_url)

        review = review_code(code)

        return review, files