from reviewer.code_reviewer import CodeReviewer

reviewer = CodeReviewer()

report = reviewer.review_git()

print(report)