# Reflection (400-600 words)

## From first prompt to launch

I built this website in one day, from the first planning prompt in the morning to the final upload in the evening. I gave Claude the assignment, the Submission Guide, the template and my facts, and we worked strictly step by step: requirements, privacy, design, the first version, deployment on InfinityFree, testing, an independent review and the launch. I enjoyed the work a lot. It showed me how much an AI assistant can do when the task is clear, and also how much still depends on the person who checks the result.

Most of the work went smoothly. The most unpleasant problem was small: after I fixed the mobile menu and uploaded the new CSS file, my phone still showed the old version. Even after we added version numbers to the CSS and JavaScript links, which should force the browser to load the new files, the normal tab did not change. I was really surprised when I opened the site in an incognito tab and everything worked. I learned that "the page does not update" is often a cache problem, not a code problem, and an incognito tab quickly shows what is really on the server.

## What I verified

I checked the site myself on a laptop and on my phone in all three languages, and my own test found that the mobile menu covered almost the whole screen, which we then redesigned into two columns. Two friends who are fluent in Kazakh checked the Kazakh text, because I do not speak Kazakh myself. One of them, Rakhat Zaure, suggested several corrections; I accepted three and rejected one, because it changed the meaning of the Racer game description. Lighthouse on the live site gave 99, 100, 100 and 100.

I also watched for mistakes made by the AI. In the wireframe Claude wrote a year of admission that I had never given, and then found and removed this mistake itself. This showed me why the rule "use only the facts I provided" matters.

The biggest surprise was in my old PP2 repository. When I checked the link we planned to put on the site, I found one of my passwords in the code — in a public repository I had not used for a long time. We removed the link, and I took care of the password and of making that repository private. It taught me that any public file should be checked for personal data, because one careless line can become a real risk.

For the review I deliberately used a second AI, ChatGPT, which had not seen how the site was built. It found a real contradiction in my privacy statement that neither Claude nor I had noticed. An AI without the context of the one who wrote the code gives a more objective review.

## Remaining limitations

The InfinityFree browser check can block simple scripts, so the automated tests were run on the local copy, not on the live URL. No screen-reader test was done. Browsers can still keep an old copy of the page for a short time after an update. The Fedora server project is unfinished, and the PP2 games have no public link.

## Next improvement

If I had more time, I would add photos and separate pages, make the interface even more convenient, and add a German version for my acquaintances in Germany, which also fits my plan to work there. Later, with more projects and achievements, I would describe them in detail, with links.
