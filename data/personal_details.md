# Personal Details

Personal details chunk to be included in the CV.
Placeholders are resolved by `scripts/load_personal_info.py` from `personal-info.env`.

```yaml
name: "{{CV_NAME}}"
headline: "{{CV_HEADLINE}}"
location: "{{CV_LOCATION}}"
email: "{{CV_EMAIL}}"
photo: "{{CV_PHOTO}}"
phone: "{{CV_PHONE}}"
social_networks:
  - network: GitHub
    username: "{{CV_GITHUB_USERNAME}}"
  - network: LinkedIn
    username: "{{CV_LINKEDIN_USERNAME}}"
```
