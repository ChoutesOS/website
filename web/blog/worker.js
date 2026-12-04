// blog.choutes.com: News & Updates of Choutes Project (Worker choutes-blog).
//   Posts: written by the maintainer on /admin (Cloudflare Access: only the maintainer can open it),
//   with pictures (R2 bucket choutes-blog), in English and Malay.
//   Readers: an account is a username and a password, with an optional e-mail address that can be used
//   instead of the username to sign in (no mail is ever sent). A recovery key is shown once when the
//   account is made; it is the only way to set a new password. Signed-in readers can comment, like or
//   dislike posts and comments, and upload their own picture (PNG, JPEG, or WebP, at most 500 KB).
//   A rude comment is not posted and blocks comments for 7 days; doing it again within a year blocks
//   comments for a year. An account not used for 30 days is deleted every day by the cron trigger; its
//   comments stay, shown as "Deleted account". What accounts do is kept for 90 days, for the maintainer on
//   /admin, with the IP address and the country of the account (comments show the country to everyone).
//   Likes without an account: one per post or comment per connection (a keyed hash of the IP address) or
//   per browser. Sign-ups: one account per connection in 3 weeks; deleting an account frees it, but two
//   deletions in 3 weeks block sign-ups from that connection for a week. Comments: replies (also by the
//   maintainer, as Choutes Project), translation by Workers AI, no links except a few, no promotion,
//   gambling, scams, adult content, contact numbers, or nonsense; at most 5 comments in 10 minutes.
//   The design (header, footer, styles) is the one of choutes.com: /blog-shell.html of choutes.com,
//   and /assets/* from choutes.com through this Worker.
// Bindings: DB (D1 choutes-blog), IMG (R2 choutes-blog), PEPPER (secret), TURNSTILE_SECRET (secret),
// TURNSTILE_SITE, ACCESS_AUD, AI (Workers AI, for translations).
const CLIENT_JS = "/* blog.choutes.com: comments, likes and dislikes, and the account page. */\n(function () {\n  \"use strict\";\n  var root = document.documentElement;\n  function ms() { return root.getAttribute(\"lang\") === \"ms\"; }\n  function lang3() { var l = root.getAttribute(\"lang\"); return l === \"ms\" || l === \"zh\" ? l : \"en\"; }\n  var ZH = {\"3 to 20 letters, digits, or _. It cannot be changed later; your display name can.\":\"3 \u5230 20 \u4e2a\u5b57\u6bcd\u3001\u6570\u5b57\u6216 _\u3002\u4e4b\u540e\u65e0\u6cd5\u66f4\u6539\uff1b\u663e\u793a\u540d\u79f0\u53ef\u4ee5\u66f4\u6539\u3002\",\"Account settings\":\"\u8d26\u6237\u8bbe\u7f6e\",\"Already have an account?\":\"\u5df2\u7ecf\u6709\u8d26\u6237\uff1f\",\"Also delete all my comments (otherwise they stay, shown as \u201cDeleted account\u201d).\":\"\u540c\u65f6\u5220\u9664\u6211\u7684\u6240\u6709\u8bc4\u8bba\uff08\u5426\u5219\u5b83\u4eec\u4f1a\u4fdd\u7559\uff0c\u663e\u793a\u4e3a\u201c\u5df2\u5220\u9664\u7684\u8d26\u6237\u201d\uff09\u3002\",\"An account made before passwords came signs in once with its token in the password field, then sets a password.\":\"\u5728\u5f15\u5165\u5bc6\u7801\u4e4b\u524d\u521b\u5efa\u7684\u8d26\u6237\uff0c\u9700\u8981\u5148\u5728\u5bc6\u7801\u6846\u4e2d\u8f93\u5165\u5176\u4ee4\u724c\u767b\u5f55\u4e00\u6b21\uff0c\u7136\u540e\u8bbe\u7f6e\u5bc6\u7801\u3002\",\"An account that is not used for 30 days is deleted by itself. You can also delete it now.\":\"30 \u5929\u672a\u4f7f\u7528\u7684\u8d26\u6237\u4f1a\u88ab\u81ea\u52a8\u5220\u9664\u3002\u60a8\u4e5f\u53ef\u4ee5\u73b0\u5728\u5220\u9664\u5b83\u3002\",\"At least 10 characters. Not your username, not an easy one, and not one used on other websites.\":\"\u81f3\u5c11 10 \u4e2a\u5b57\u7b26\u3002\u4e0d\u8981\u4f7f\u7528\u60a8\u7684\u7528\u6237\u540d\u3001\u7b80\u5355\u7684\u5bc6\u7801\uff0c\u6216\u5728\u5176\u4ed6\u7f51\u7ad9\u4f7f\u7528\u8fc7\u7684\u5bc6\u7801\u3002\",\"At least 10 characters; not your username.\":\"\u81f3\u5c11 10 \u4e2a\u5b57\u7b26\uff1b\u4e0d\u80fd\u662f\u60a8\u7684\u7528\u6237\u540d\u3002\",\"Back to the news\":\"\u8fd4\u56de\u65b0\u95fb\",\"Be the first to say what you think.\":\"\u6210\u4e3a\u7b2c\u4e00\u4e2a\u53d1\u8868\u770b\u6cd5\u7684\u4eba\u3002\",\"Bio\":\"\u4e2a\u4eba\u7b80\u4ecb\",\"Cancel\":\"\u53d6\u6d88\",\"Change the password\":\"\u66f4\u6539\u5bc6\u7801\",\"Changing it signs out your other devices.\":\"\u66f4\u6539\u540e\uff0c\u60a8\u7684\u5176\u4ed6\u8bbe\u5907\u4f1a\u9000\u51fa\u767b\u5f55\u3002\",\"Comment\":\"\u8bc4\u8bba\",\"Comments\":\"\u8bc4\u8bba\",\"Comments of deleted accounts stay, shown as \u201cDeleted account\u201d.\":\"\u5df2\u5220\u9664\u8d26\u6237\u7684\u8bc4\u8bba\u4f1a\u4fdd\u7559\uff0c\u663e\u793a\u4e3a\u201c\u5df2\u5220\u9664\u7684\u8d26\u6237\u201d\u3002\",\"Continue\":\"\u7ee7\u7eed\",\"Copied\":\"\u5df2\u590d\u5236\",\"Copy\":\"\u590d\u5236\",\"Copy link\":\"\u590d\u5236\u94fe\u63a5\",\"Copy the address\":\"\u590d\u5236\u5730\u5740\",\"Create account\":\"\u521b\u5efa\u8d26\u6237\",\"Create an account\":\"\u521b\u5efa\u8d26\u6237\",\"Delete\":\"\u5220\u9664\",\"Delete for good?\":\"\u6c38\u4e45\u5220\u9664\uff1f\",\"Delete it for good: press again\":\"\u6c38\u4e45\u5220\u9664\uff1a\u518d\u6309\u4e00\u6b21\",\"Delete my account\":\"\u5220\u9664\u6211\u7684\u8d26\u6237\",\"Delete the account\":\"\u5220\u9664\u8d26\u6237\",\"Deleted account\":\"\u5df2\u5220\u9664\u7684\u8d26\u6237\",\"Display name\":\"\u663e\u793a\u540d\u79f0\",\"Download\":\"\u4e0b\u8f7d\",\"Download Choutes Project\":\"\u4e0b\u8f7d Choutes Project\",\"E-mail (optional)\":\"\u7535\u5b50\u90ae\u4ef6\uff08\u53ef\u9009\uff09\",\"Edit my profile\":\"\u7f16\u8f91\u6211\u7684\u4e2a\u4eba\u8d44\u6599\",\"Fair: a longer one is safer\":\"\u4e00\u822c\uff1a\u66f4\u957f\u4f1a\u66f4\u5b89\u5168\",\"Fill in every field.\":\"\u8bf7\u586b\u5199\u6240\u6709\u5b57\u6bb5\u3002\",\"Follow the news\":\"\u5173\u6ce8\u65b0\u95fb\",\"Gender\":\"\u6027\u522b\",\"Good\":\"\u826f\u597d\",\"Good to know\":\"\u987b\u77e5\",\"I am 13 years old or older.\":\"\u6211\u5df2\u5e74\u6ee1 13 \u5c81\u3002\",\"I have read and agree to the <a href=\\\"https://choutes.com/terms.html#news\\\" target=\\\"_blank\\\" rel=\\\"noopener\\\">Terms of Use</a>, including the rules for comments, and the <a href=\\\"https://choutes.com/privacy.html#news\\\" target=\\\"_blank\\\" rel=\\\"noopener\\\">Privacy Policy</a>.\":\"\u6211\u5df2\u9605\u8bfb\u5e76\u540c\u610f<a href=\\\"https://choutes.com/terms.html#news\\\" target=\\\"_blank\\\" rel=\\\"noopener\\\">\u4f7f\u7528\u6761\u6b3e</a>\uff08\u5305\u62ec\u8bc4\u8bba\u89c4\u5219\uff09\u548c<a href=\\\"https://choutes.com/privacy.html#news\\\" target=\\\"_blank\\\" rel=\\\"noopener\\\">\u9690\u79c1\u653f\u7b56</a>\u3002\",\"I have saved my recovery key.\":\"\u6211\u5df2\u4fdd\u5b58\u6062\u590d\u5bc6\u94a5\u3002\",\"In the feed now\":\"\u8ba2\u9605\u6e90\u4e2d\u7684\u5185\u5bb9\",\"Join the conversation\":\"\u52a0\u5165\u8ba8\u8bba\",\"Just now\":\"\u521a\u521a\",\"Latest\":\"\u6700\u65b0\",\"Latest comments\":\"\u6700\u65b0\u8bc4\u8bba\",\"Lets you sign in with it instead of the username. Never shown to others; no mail is sent.\":\"\u53ef\u4ee5\u7528\u5b83\u4ee3\u66ff\u7528\u6237\u540d\u767b\u5f55\u3002\u4e0d\u4f1a\u663e\u793a\u7ed9\u5176\u4ed6\u4eba\uff1b\u4e0d\u4f1a\u53d1\u9001\u4efb\u4f55\u90ae\u4ef6\u3002\",\"Link copied\":\"\u94fe\u63a5\u5df2\u590d\u5236\",\"Loading the comments\u2026\":\"\u6b63\u5728\u52a0\u8f7d\u8bc4\u8bba\u2026\",\"Loading\u2026\":\"\u6b63\u5728\u52a0\u8f7d\u2026\",\"Lost your recovery key? Make a new one; the old one stops working.\":\"\u4e22\u5931\u4e86\u6062\u590d\u5bc6\u94a5\uff1f\u751f\u6210\u4e00\u4e2a\u65b0\u7684\uff1b\u65e7\u7684\u4f1a\u5931\u6548\u3002\",\"Make a new recovery key\":\"\u751f\u6210\u65b0\u7684\u6062\u590d\u5bc6\u94a5\",\"More news\":\"\u66f4\u591a\u65b0\u95fb\",\"My profile\":\"\u6211\u7684\u4e2a\u4eba\u8d44\u6599\",\"New versions, updates, and what is coming\":\"\u65b0\u7248\u672c\u3001\u66f4\u65b0\u4ee5\u53ca\u5373\u5c06\u63a8\u51fa\u7684\u5185\u5bb9\",\"Newer\":\"\u8f83\u65b0\",\"Newest\":\"\u6700\u65b0\",\"News\":\"\u65b0\u95fb\",\"No account yet?\":\"\u8fd8\u6ca1\u6709\u8d26\u6237\uff1f\",\"No comments yet\":\"\u8fd8\u6ca1\u6709\u8bc4\u8bba\",\"No comments yet.\":\"\u8fd8\u6ca1\u6709\u8bc4\u8bba\u3002\",\"No links. Shown on your profile.\":\"\u4e0d\u80fd\u5305\u542b\u94fe\u63a5\u3002\u663e\u793a\u5728\u60a8\u7684\u4e2a\u4eba\u8d44\u6599\u4e2d\u3002\",\"No post matches your search.\":\"\u6ca1\u6709\u4e0e\u60a8\u7684\u641c\u7d22\u5339\u914d\u7684\u6587\u7ae0\u3002\",\"No posts yet.\":\"\u8fd8\u6ca1\u6709\u6587\u7ae0\u3002\",\"Official\":\"\u5b98\u65b9\",\"Older\":\"\u8f83\u65e7\",\"Older news\":\"\u8f83\u65e9\u7684\u65b0\u95fb\",\"Only the maintainer sees reports. The writer is not told who reported.\":\"\u53ea\u6709\u7ef4\u62a4\u8005\u80fd\u770b\u5230\u4e3e\u62a5\u3002\u8bc4\u8bba\u8005\u4e0d\u4f1a\u77e5\u9053\u662f\u8c01\u4e3e\u62a5\u7684\u3002\",\"Only to sign in when you forget your username. Never shown, and no mail is sent.\":\"\u4ec5\u5728\u60a8\u5fd8\u8bb0\u7528\u6237\u540d\u65f6\u7528\u4e8e\u767b\u5f55\u3002\u4e0d\u4f1a\u663e\u793a\uff0c\u4e5f\u4e0d\u4f1a\u53d1\u9001\u4efb\u4f55\u90ae\u4ef6\u3002\",\"Optional. When chosen, it is shown on your profile.\":\"\u53ef\u9009\u3002\u9009\u62e9\u540e\u4f1a\u663e\u793a\u5728\u60a8\u7684\u4e2a\u4eba\u8d44\u6599\u4e2d\u3002\",\"PNG, JPEG, or WebP only.\":\"\u4ec5\u9650 PNG\u3001JPEG \u6216 WebP\u3002\",\"PNG, JPEG, or WebP, at most 500 KB.\":\"PNG\u3001JPEG \u6216 WebP\uff0c\u6700\u5927 500 KB\u3002\",\"Page not found\":\"\u627e\u4e0d\u5230\u9875\u9762\",\"Password\":\"\u5bc6\u7801\",\"Picture\":\"\u5934\u50cf\",\"Profile\":\"\u4e2a\u4eba\u8d44\u6599\",\"Rate Choutes Project\":\"\u4e3a Choutes Project \u8bc4\u5206\",\"Read the story\":\"\u9605\u8bfb\u5168\u6587\",\"Reading needs no account. With one you can join in:\":\"\u9605\u8bfb\u65e0\u9700\u8d26\u6237\u3002\u6709\u4e86\u8d26\u6237\uff0c\u60a8\u53ef\u4ee5\u53c2\u4e0e\uff1a\",\"Recovery key\":\"\u6062\u590d\u5bc6\u94a5\",\"Remembered it?\":\"\u60f3\u8d77\u6765\u4e86\uff1f\",\"Remove the picture\":\"\u79fb\u9664\u5934\u50cf\",\"Reply\":\"\u56de\u590d\",\"Report\":\"\u4e3e\u62a5\",\"Report a problem\":\"\u62a5\u544a\u95ee\u9898\",\"Report this comment\":\"\u4e3e\u62a5\u8fd9\u6761\u8bc4\u8bba\",\"Save\":\"\u4fdd\u5b58\",\"Saved.\":\"\u5df2\u4fdd\u5b58\u3002\",\"Search\":\"\u641c\u7d22\",\"See all news\":\"\u67e5\u770b\u6240\u6709\u65b0\u95fb\",\"Send the report\":\"\u53d1\u9001\u4e3e\u62a5\",\"Set a password\":\"\u8bbe\u7f6e\u5bc6\u7801\",\"Set the new password\":\"\u8bbe\u7f6e\u65b0\u5bc6\u7801\",\"Set the password\":\"\u8bbe\u7f6e\u5bc6\u7801\",\"Sign in\":\"\u767b\u5f55\",\"Sign in or create an account\":\"\u767b\u5f55\u6216\u521b\u5efa\u8d26\u6237\",\"Sign in to comment and to have your own profile. Liking and disliking works without an account. A username and a password are enough; an e-mail address is optional.\":\"\u767b\u5f55\u540e\u5373\u53ef\u8bc4\u8bba\u5e76\u62e5\u6709\u81ea\u5df1\u7684\u4e2a\u4eba\u8d44\u6599\u3002\u70b9\u8d5e\u548c\u70b9\u8e29\u65e0\u9700\u8d26\u6237\u3002\u53ea\u9700\u7528\u6237\u540d\u548c\u5bc6\u7801\uff1b\u7535\u5b50\u90ae\u4ef6\u5730\u5740\u662f\u53ef\u9009\u7684\u3002\",\"Sign in to comment. Liking and disliking works without an account.\":\"\u767b\u5f55\u540e\u5373\u53ef\u8bc4\u8bba\u3002\u70b9\u8d5e\u548c\u70b9\u8e29\u65e0\u9700\u8d26\u6237\u3002\",\"Sign in to reply.\":\"\u767b\u5f55\u540e\u5373\u53ef\u56de\u590d\u3002\",\"Sign in to report a comment.\":\"\u767b\u5f55\u540e\u5373\u53ef\u4e3e\u62a5\u8bc4\u8bba\u3002\",\"Sign out\":\"\u9000\u51fa\u767b\u5f55\",\"Something went wrong. Try again.\":\"\u51fa\u4e86\u70b9\u95ee\u9898\u3002\u8bf7\u91cd\u8bd5\u3002\",\"Strong\":\"\u5f3a\",\"Thank you. The maintainer will look at it.\":\"\u8c22\u8c22\u3002\u7ef4\u62a4\u8005\u4f1a\u8fdb\u884c\u67e5\u770b\u3002\",\"The account is deleted.\":\"\u8d26\u6237\u5df2\u5220\u9664\u3002\",\"The comments cannot be loaded right now.\":\"\u6682\u65f6\u65e0\u6cd5\u52a0\u8f7d\u8bc4\u8bba\u3002\",\"The fastest way is the #bug-reports channel on Discord. GitHub issues work too.\":\"\u6700\u5feb\u7684\u65b9\u5f0f\u662f Discord \u4e0a\u7684 #bug-reports \u9891\u9053\u3002\u4e5f\u53ef\u4ee5\u4f7f\u7528 GitHub issues\u3002\",\"The newest version of Choutes Project.\":\"Choutes Project \u7684\u6700\u65b0\u7248\u672c\u3002\",\"The old recovery key does not work any more.\":\"\u65e7\u7684\u6062\u590d\u5bc6\u94a5\u5df2\u5931\u6548\u3002\",\"The password is changed.\":\"\u5bc6\u7801\u5df2\u66f4\u6539\u3002\",\"The password is set.\":\"\u5bc6\u7801\u5df2\u8bbe\u7f6e\u3002\",\"The picture is removed.\":\"\u5934\u50cf\u5df2\u79fb\u9664\u3002\",\"The picture is saved.\":\"\u5934\u50cf\u5df2\u4fdd\u5b58\u3002\",\"The two passwords are not the same.\":\"\u4e24\u6b21\u8f93\u5165\u7684\u5bc6\u7801\u4e0d\u4e00\u81f4\u3002\",\"This is the RSS feed of the news of Choutes Project. Add its address to a feed reader app, and every new post appears there by itself. No account and no e-mail are needed.\":\"\u8fd9\u662f Choutes Project \u65b0\u95fb\u7684 RSS \u8ba2\u9605\u6e90\u3002\u5c06\u5176\u5730\u5740\u6dfb\u52a0\u5230\u8ba2\u9605\u9605\u8bfb\u5668\u5e94\u7528\u4e2d\uff0c\u6bcf\u7bc7\u65b0\u6587\u7ae0\u90fd\u4f1a\u81ea\u52a8\u51fa\u73b0\u5728\u90a3\u91cc\u3002\u65e0\u9700\u8d26\u6237\uff0c\u4e5f\u65e0\u9700\u7535\u5b50\u90ae\u4ef6\u3002\",\"This is your recovery key. If you forget your password, it is the only way back into the account. Save it now in a password manager or write it down: it is shown only this once, and nobody can send it to you.\":\"\u8fd9\u662f\u60a8\u7684\u6062\u590d\u5bc6\u94a5\u3002\u5982\u679c\u5fd8\u8bb0\u5bc6\u7801\uff0c\u8fd9\u662f\u91cd\u65b0\u8fdb\u5165\u8d26\u6237\u7684\u552f\u4e00\u65b9\u6cd5\u3002\u8bf7\u7acb\u5373\u5c06\u5176\u4fdd\u5b58\u5728\u5bc6\u7801\u7ba1\u7406\u5668\u4e2d\u6216\u6284\u5199\u4e0b\u6765\uff1a\u5b83\u53ea\u4f1a\u663e\u793a\u8fd9\u4e00\u6b21\uff0c\u4e5f\u6ca1\u6709\u4eba\u80fd\u53d1\u9001\u7ed9\u60a8\u3002\",\"This page does not exist. <a href=\\\"/\\\">See all news</a>.\":\"\u6b64\u9875\u9762\u4e0d\u5b58\u5728\u3002<a href=\\\"/\\\">\u67e5\u770b\u6240\u6709\u65b0\u95fb</a>\u3002\",\"This user does not exist\":\"\u6b64\u7528\u6237\u4e0d\u5b58\u5728\",\"Tick both boxes to create the account.\":\"\u8bf7\u52fe\u9009\u4e24\u4e2a\u590d\u9009\u6846\u4ee5\u521b\u5efa\u8d26\u6237\u3002\",\"Too short\":\"\u592a\u77ed\",\"Top\":\"\u70ed\u95e8\",\"Top stories\":\"\u70ed\u95e8\u6587\u7ae0\",\"Translate to English\":\"\u7ffb\u8bd1\u6210\u4e2d\u6587\",\"Translated by Workers AI \u00b7 Show the original\":\"\u7531 Workers AI \u7ffb\u8bd1 \u00b7 \u663e\u793a\u539f\u6587\",\"Tried it? A review on SourceForge takes a minute and helps other people find Choutes Project.\":\"\u7528\u8fc7\u4e86\u5417\uff1f\u5728 SourceForge \u4e0a\u5199\u4e00\u6761\u8bc4\u4ef7\u53ea\u9700\u4e00\u5206\u949f\uff0c\u8fd8\u80fd\u5e2e\u52a9\u5176\u4ed6\u4eba\u53d1\u73b0 Choutes Project\u3002\",\"Upload a picture\":\"\u4e0a\u4f20\u5934\u50cf\",\"Upload another picture\":\"\u4e0a\u4f20\u53e6\u4e00\u5f20\u5934\u50cf\",\"Uploading\u2026\":\"\u6b63\u5728\u4e0a\u4f20\u2026\",\"Username:\":\"\u7528\u6237\u540d\uff1a\",\"View the XML\":\"\u67e5\u770b XML\",\"Wait for the check that you are a person to finish, then try again.\":\"\u8bf7\u7b49\u5f85\u4eba\u673a\u9a8c\u8bc1\u5b8c\u6210\uff0c\u7136\u540e\u91cd\u8bd5\u3002\",\"Was this helpful?\":\"\u8fd9\u7bc7\u6587\u7ae0\u6709\u5e2e\u52a9\u5417\uff1f\",\"Without a picture of your own, your account has its own colour that no account next to it has.\":\"\u6ca1\u6709\u81ea\u5df1\u7684\u5934\u50cf\u65f6\uff0c\u60a8\u7684\u8d26\u6237\u4f1a\u6709\u4e00\u79cd\u4e13\u5c5e\u989c\u8272\uff0c\u4e0e\u76f8\u90bb\u7684\u8d26\u6237\u90fd\u4e0d\u540c\u3002\",\"Write a review\":\"\u64b0\u5199\u8bc4\u4ef7\",\"You already reacted from this connection; your earlier choice was changed.\":\"\u60a8\u5df2\u7ecf\u4ece\u6b64\u7f51\u7edc\u8fde\u63a5\u505a\u51fa\u8fc7\u53cd\u5e94\uff1b\u4e4b\u524d\u7684\u9009\u62e9\u5df2\u88ab\u66f4\u6539\u3002\",\"You reported this comment already. Thank you.\":\"\u60a8\u5df2\u7ecf\u4e3e\u62a5\u8fc7\u8fd9\u6761\u8bc4\u8bba\u3002\u8c22\u8c22\u3002\",\"Your account\":\"\u60a8\u7684\u8d26\u6237\",\"Your account for the news\":\"\u60a8\u7684\u65b0\u95fb\u8d26\u6237\",\"Your account is ready\":\"\u60a8\u7684\u8d26\u6237\u5df2\u5c31\u7eea\",\"Your account was made with a token. From now on you sign in with a password; the token stays your recovery key.\":\"\u60a8\u7684\u8d26\u6237\u662f\u7528\u4ee4\u724c\u521b\u5efa\u7684\u3002\u4ece\u73b0\u5728\u8d77\u60a8\u4f7f\u7528\u5bc6\u7801\u767b\u5f55\uff1b\u4ee4\u724c\u4ecd\u662f\u60a8\u7684\u6062\u590d\u5bc6\u94a5\u3002\",\"Your new recovery key\":\"\u60a8\u7684\u65b0\u6062\u590d\u5bc6\u94a5\",\"Your own picture.\":\"\u60a8\u81ea\u5df1\u7684\u5934\u50cf\u3002\",\"comments\":\"\u6761\u8bc4\u8bba\",\"likes received\":\"\u83b7\u5f97\u7684\u8d5e\",\"member since\":\"\u6ce8\u518c\u4e8e\",\"updated\":\"\u66f4\u65b0\u4e8e\",\"was never made, or the account was deleted: by its owner, by the system after 30 days without use, or by the maintainer.\":\"\u4ece\u672a\u88ab\u521b\u5efa\uff0c\u6216\u8be5\u8d26\u6237\u5df2\u88ab\u5220\u9664\uff1a\u88ab\u5176\u6240\u6709\u8005\u5220\u9664\u3001\u56e0 30 \u5929\u672a\u4f7f\u7528\u88ab\u7cfb\u7edf\u5220\u9664\uff0c\u6216\u88ab\u7ef4\u62a4\u8005\u5220\u9664\u3002\",\"Reset password\":\"\u91cd\u7f6e\u5bc6\u7801\",\"Welcome back\":\"\u6b22\u8fce\u56de\u6765\",\"Sign in with your username or e-mail address, and your password.\":\"\u4f7f\u7528\u60a8\u7684\u7528\u6237\u540d\u6216\u7535\u5b50\u90ae\u4ef6\u5730\u5740\u4ee5\u53ca\u5bc6\u7801\u767b\u5f55\u3002\",\"Username or e-mail\":\"\u7528\u6237\u540d\u6216\u7535\u5b50\u90ae\u4ef6\",\"Create one\":\"\u521b\u5efa\u4e00\u4e2a\",\"Forgot the password?\":\"\u5fd8\u8bb0\u5bc6\u7801\uff1f\",\"Comment on the posts\":\"\u8bc4\u8bba\u6587\u7ae0\",\"Ask about an update, or tell what you see on your computer.\":\"\u8be2\u95ee\u6709\u5173\u66f4\u65b0\u7684\u95ee\u9898\uff0c\u6216\u5206\u4eab\u60a8\u5728\u7535\u8111\u4e0a\u770b\u5230\u7684\u60c5\u51b5\u3002\",\"Like or dislike\":\"\u70b9\u8d5e\u6216\u70b9\u8e29\",\"Posts and comments, so the useful ones stand out.\":\"\u6587\u7ae0\u548c\u8bc4\u8bba\uff0c\u8ba9\u6709\u7528\u7684\u5185\u5bb9\u8131\u9896\u800c\u51fa\u3002\",\"Your own name and picture\":\"\u60a8\u81ea\u5df1\u7684\u540d\u5b57\u548c\u5934\u50cf\",\"Your own picture (at most 500 KB), or a colour that is only your account's.\":\"\u60a8\u81ea\u5df1\u7684\u5934\u50cf\uff08\u6700\u5927 500 KB\uff09\uff0c\u6216\u60a8\u8d26\u6237\u4e13\u5c5e\u7684\u989c\u8272\u3002\",\"E-mail is optional\":\"\u7535\u5b50\u90ae\u4ef6\u662f\u53ef\u9009\u7684\",\"A username and a password are enough; with an e-mail address you can also sign in with it. No mail is ever sent: keep the recovery key, it is the only way back when you forget the password.\":\"\u53ea\u9700\u7528\u6237\u540d\u548c\u5bc6\u7801\uff1b\u63d0\u4f9b\u7535\u5b50\u90ae\u4ef6\u5730\u5740\u540e\u4e5f\u53ef\u4ee5\u7528\u5b83\u767b\u5f55\u3002\u7f51\u7ad9\u4ece\u4e0d\u53d1\u9001\u90ae\u4ef6\uff1a\u8bf7\u4fdd\u5b58\u597d\u6062\u590d\u5bc6\u94a5\uff0c\u5fd8\u8bb0\u5bc6\u7801\u65f6\u8fd9\u662f\u552f\u4e00\u7684\u627e\u56de\u65b9\u6cd5\u3002\",\"30 days\":\"30 \u5929\",\"An account not used for 30 days is deleted by itself; its comments stay, as \u201cDeleted account\u201d.\":\"30 \u5929\u672a\u4f7f\u7528\u7684\u8d26\u6237\u4f1a\u88ab\u81ea\u52a8\u5220\u9664\uff1b\u5176\u8bc4\u8bba\u4f1a\u4fdd\u7559\uff0c\u663e\u793a\u4e3a\u201c\u5df2\u5220\u9664\u7684\u8d26\u6237\u201d\u3002\",\"Be kind\":\"\u53cb\u5584\u5f85\u4eba\",\"A rude comment is not posted and blocks comments for 7 days; again within a year, for a year.\":\"\u7c97\u9c81\u7684\u8bc4\u8bba\u4e0d\u4f1a\u53d1\u5e03\uff0c\u5e76\u4f1a\u88ab\u7981\u6b62\u8bc4\u8bba 7 \u5929\uff1b\u4e00\u5e74\u5185\u518d\u6b21\u8fdd\u89c4\uff0c\u5219\u7981\u6b62\u4e00\u5e74\u3002\",\"Found a problem?\":\"\u53d1\u73b0\u95ee\u9898\uff1f\",\"Reports are solved fastest in #bug-reports on <a href=\\\"https://discord.gg/nYdsKv7Fra\\\" target=\\\"_blank\\\" rel=\\\"noopener\\\">Discord</a>.\":\"\u5728 <a href=\\\"https://discord.gg/nYdsKv7Fra\\\" target=\\\"_blank\\\" rel=\\\"noopener\\\">Discord</a> \u7684 #bug-reports \u9891\u9053\u4e2d\u62a5\u544a\uff0c\u95ee\u9898\u89e3\u51b3\u5f97\u6700\u5feb\u3002\",\"Your data\":\"\u60a8\u7684\u6570\u636e\",\"What is kept is in the <a href=\\\"https://choutes.com/privacy.html\\\">Privacy Policy</a>. The IP address is seen only by the maintainer, against spam; no tracking, no advertising.\":\"\u4fdd\u7559\u54ea\u4e9b\u4fe1\u606f\u89c1<a href=\\\"https://choutes.com/privacy.html\\\">\u9690\u79c1\u653f\u7b56</a>\u3002IP \u5730\u5740\u53ea\u6709\u7ef4\u62a4\u8005\u80fd\u770b\u5230\uff0c\u7528\u4e8e\u963b\u6b62\u5783\u573e\u4fe1\u606f\uff1b\u6ca1\u6709\u8ddf\u8e2a\uff0c\u6ca1\u6709\u5e7f\u544a\u3002\",\"News &amp; Updates\":\"\u65b0\u95fb\u4e0e\u66f4\u65b0\",\"News & Updates\":\"\u65b0\u95fb\u4e0e\u66f4\u65b0\"};\n  function both3(en, m, z) { return '<span lang=\"en\" data-hz>' + en + '</span><span lang=\"ms\">' + m + '</span><span lang=\"zh\">' + z + \"</span>\"; }\n  function both(en, m) {\n    var z = ZH[en];\n    if (z) return '<span lang=\"en\" data-hz>' + en + '</span><span lang=\"ms\">' + m + '</span><span lang=\"zh\">' + z + \"</span>\";\n    return '<span lang=\"en\">' + en + '</span><span lang=\"ms\">' + m + \"</span>\";\n  }\n  function esc(s) { return String(s == null ? \"\" : s).replace(/[&<>\"']/g, function (c) { return { \"&\": \"&amp;\", \"<\": \"&lt;\", \">\": \"&gt;\", '\"': \"&quot;\", \"'\": \"&#39;\" }[c]; }); }\n  function handle(r) {\n    return r.json().catch(function () { return {}; }).then(function (d) { if (!r.ok) { var e = new Error(d.error || r.status); e.data = d; throw e; } return d; });\n  }\n  function api(path, body) {\n    return fetch(\"/api/\" + path, body === undefined ? { credentials: \"same-origin\" } : {\n      method: \"POST\", credentials: \"same-origin\", headers: { \"content-type\": \"application/json\" }, body: JSON.stringify(body)\n    }).then(handle);\n  }\n  function errText(e) { var d = e.data || {}; return d.error ? both(esc(d.error), esc(d.error_ms || d.error)) : both(\"Something went wrong. Try again.\", \"Sesuatu tidak kena. Cuba lagi.\"); }\n  function day(sec) { return new Date(sec * 1000).toISOString().slice(0, 10); }\n  // \"Just now\", \"5 minutes ago\", \"2 hours ago\", \"3 days ago\", \"2 weeks ago\"; after 30 days the date.\n  function when(sec) {\n    var s = Math.max(0, Math.floor(Date.now() / 1000 - sec));\n    var ZHU = { minit: \"\u5206\u949f\", jam: \"\u5c0f\u65f6\", hari: \"\u5929\", minggu: \"\u5468\" };\n    var n = function (v, one, many, m) { return both3(v + \" \" + (v === 1 ? one : many) + \" ago\", v + \" \" + m + \" lalu\", v + \" \" + ZHU[m] + \"\u524d\"); };\n    if (s < 60) return both(\"Just now\", \"Baru sahaja\");\n    if (s < 3600) return n(Math.floor(s / 60), \"minute\", \"minutes\", \"minit\");\n    if (s < 86400) return n(Math.floor(s / 3600), \"hour\", \"hours\", \"jam\");\n    if (s < 7 * 86400) return n(Math.floor(s / 86400), \"day\", \"days\", \"hari\");\n    if (s < 30 * 86400) return n(Math.floor(s / 604800), \"week\", \"weeks\", \"minggu\");\n    var d = new Date(sec * 1000), o = { day: \"numeric\", month: \"long\", year: \"numeric\", timeZone: \"Asia/Kuala_Lumpur\" };\n    return both3(esc(d.toLocaleDateString(\"en-GB\", o)), esc(d.toLocaleDateString(\"ms-MY\", o)), esc(d.toLocaleDateString(\"zh-CN\", o)));\n  }\n  function tick() {\n    document.querySelectorAll(\"time[data-ts]\").forEach(function (el) { el.innerHTML = when(parseInt(el.getAttribute(\"data-ts\"), 10)); });\n  }\n  setInterval(tick, 60000);\n  // A picture: the own one (url); else the mascot on the gradient of the account (hue); null: a deleted\n  // account; \"official\": Choutes Project.\n  var POSES = [\"stand\", \"wave\", \"celebrate\", \"explorer\"];\n  function avatar(a, url, size, hue) {\n    var st = ' style=\"width:' + size + \"px;height:\" + size + \"px\";\n    if (url) return '<span class=\"bl-av bl-av-own\"' + st + '\"><img src=\"' + esc(url) + '\" alt=\"\"></span>';\n    if (a === null) return '<span class=\"bl-av bl-av-gone\"' + st + '\"></span>';\n    if (a === \"official\") return '<span class=\"bl-av bl-av-official\"' + st + '\"><img src=\"/assets/img/icon.svg\" alt=\"\"></span>';\n    var pose = String(a || \"stand\").split(\"-\")[0];\n    if (POSES.indexOf(pose) < 0) pose = \"stand\";\n    return '<span class=\"bl-av bl-av-h\"' + st + \";--h:\" + (parseInt(hue, 10) || 0) + '\"><img src=\"/assets/img/mascot-' + pose + '.svg\" alt=\"\"></span>';\n  }\n  // The flag and the name of a country (ISO code), in the language of the page.\n  function country(cc) {\n    if (!/^[A-Z]{2}$/.test(cc || \"\")) return \"\";\n    var flag = String.fromCodePoint(0x1F1E6 + cc.charCodeAt(0) - 65, 0x1F1E6 + cc.charCodeAt(1) - 65), name = cc;\n    try { name = new Intl.DisplayNames([lang3() === \"zh\" ? \"zh-Hans\" : lang3()], { type: \"region\" }).of(cc); } catch (e) {}\n    return '<span class=\"bl-cc\" title=\"' + esc(name) + '\"><span class=\"bl-flag-e\" aria-hidden=\"true\">' + flag + '</span><span class=\"bl-cc-n\">' + esc(name) + \"</span></span>\";\n  }\n  var UP = '<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M7 11v9H4v-9zM7 11l4-8a2 2 0 012 2v4h5.5a2 2 0 012 2.3l-1.2 7A2 2 0 0117.3 20H7\"/></svg>';\n  var DOWN = '<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M17 13V4h3v9zM17 13l-4 8a2 2 0 01-2-2v-4H5.5a2 2 0 01-2-2.3l1.2-7A2 2 0 016.7 4H17\"/></svg>';\n  var me = null;\n  var TRASH = '<svg class=\"bl-flag\" viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>';\n  var REPLY = '<svg class=\"bl-flag\" viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M10 8L4 13l6 5M4 13h10a6 6 0 016 6\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>';\n  var TRANSLATE = '<svg class=\"bl-flag\" viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M4 5h9M8.5 3v2M6 5c.5 3 2.5 5.5 5 7M11 5c-.5 3-3 6-6.5 8M13 20l4-9 4 9M14.5 17h5\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>';\n  var FLAG = '<svg class=\"bl-flag\" viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M5 21V4M5 4h11l-2 4 2 4H5\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>';\n\n  // The account button in the header: \"Sign in\" without an account; the picture and a menu with one.\n  var USER = '<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><circle cx=\"12\" cy=\"8\" r=\"4\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\"/><path d=\"M4 21a8 8 0 0116 0\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\"/></svg>';\n  var CARET = '<svg class=\"bl-caret\" viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M6 9l6 6 6-6\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>';\n  var GEAR = '<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><circle cx=\"12\" cy=\"12\" r=\"3\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\"/><path d=\"M19.4 15a1.7 1.7 0 00.3 1.8l.1.1a2 2 0 11-2.8 2.8l-.1-.1a1.7 1.7 0 00-1.8-.3 1.7 1.7 0 00-1 1.5V21a2 2 0 11-4 0v-.1a1.7 1.7 0 00-1.1-1.5 1.7 1.7 0 00-1.8.3l-.1.1a2 2 0 11-2.8-2.8l.1-.1a1.7 1.7 0 00.3-1.8 1.7 1.7 0 00-1.5-1H3a2 2 0 110-4h.1a1.7 1.7 0 001.5-1.1 1.7 1.7 0 00-.3-1.8l-.1-.1a2 2 0 112.8-2.8l.1.1a1.7 1.7 0 001.8.3H9a1.7 1.7 0 001-1.5V3a2 2 0 114 0v.1a1.7 1.7 0 001 1.5 1.7 1.7 0 001.8-.3l.1-.1a2 2 0 112.8 2.8l-.1.1a1.7 1.7 0 00-.3 1.8V9a1.7 1.7 0 001.5 1H21a2 2 0 110 4h-.1a1.7 1.7 0 00-1.5 1z\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\"/></svg>';\n  var OUT = '<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M15 4h4v16h-4M10 8l-4 4 4 4M6 12h10\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>';\n  function here() { return encodeURIComponent(location.pathname + location.search + location.hash); }\n  function showMe() {\n    document.querySelectorAll(\"[data-bl-account]\").forEach(function (l) {\n      l.innerHTML = me ? both(\"Your account\", \"Akaun anda\") : both(\"Sign in or create an account\", \"Log masuk atau buat akaun\");\n    });\n    document.querySelectorAll(\"[data-bl-acct]\").forEach(function (box) {\n      if (!me) {\n        box.innerHTML = '<a class=\"bl-acct-in\" href=\"/account?next=' + here() + '\">' + USER + '<span class=\"bl-acct-label\">' + both(\"Sign in\", \"Log masuk\") + \"</span></a>\";\n        return;\n      }\n      box.innerHTML = '<button type=\"button\" class=\"bl-acct-btn\" aria-haspopup=\"true\" aria-expanded=\"false\" title=\"' + esc(me.display_name) + '\">' + avatar(me.avatar, me.avatar_url, 30, me.hue) +\n        '<span class=\"bl-acct-label\">' + esc(me.display_name) + \"</span>\" + CARET + \"</button>\" +\n        '<div class=\"bl-acct-menu\" role=\"menu\"><div class=\"bl-acct-head\">' + avatar(me.avatar, me.avatar_url, 42, me.hue) + \"<div><strong>\" + esc(me.display_name) + \"</strong><span>@\" + esc(me.username) + \"</span></div></div>\" +\n        (me.blocked_until ? '<p class=\"bl-acct-warn\">' + both(\"Comments blocked until \" + day(me.blocked_until), \"Ulasan disekat sehingga \" + day(me.blocked_until)) + \"</p>\" : \"\") +\n        '<a role=\"menuitem\" href=\"/u/' + encodeURIComponent(me.username) + '\">' + USER + both(\"My profile\", \"Profil saya\") + \"</a>\" +\n        '<a role=\"menuitem\" href=\"/account\">' + GEAR + both(\"Account settings\", \"Tetapan akaun\") + \"</a>\" +\n        '<button type=\"button\" role=\"menuitem\" data-bl-signout>' + OUT + both(\"Sign out\", \"Log keluar\") + \"</button></div>\";\n    });\n  }\n  document.addEventListener(\"click\", function (e) {\n    var open = document.querySelector(\".bl-acct.open\");\n    var btn = e.target.closest(\".bl-acct-btn\");\n    if (btn) {\n      var box = btn.parentNode, on = !box.classList.contains(\"open\");\n      box.classList.toggle(\"open\", on);\n      btn.setAttribute(\"aria-expanded\", on ? \"true\" : \"false\");\n      return;\n    }\n    if (e.target.closest(\"[data-bl-signout]\")) {\n      api(\"logout\", {}).then(function () { location.reload(); });\n      return;\n    }\n    if (open && !e.target.closest(\".bl-acct-menu\")) { open.classList.remove(\"open\"); open.querySelector(\".bl-acct-btn\").setAttribute(\"aria-expanded\", \"false\"); }\n  });\n  document.addEventListener(\"keydown\", function (e) {\n    var open = document.querySelector(\".bl-acct.open\");\n    if (e.key === \"Escape\" && open) { open.classList.remove(\"open\"); open.querySelector(\".bl-acct-btn\").focus(); }\n  });\n  function reactBar(kind, id, likes, dislikes, mine) {\n    return '<div class=\"bl-rx\" data-kind=\"' + kind + '\" data-id=\"' + id + '\">' +\n      '<button type=\"button\" class=\"bl-rx-btn' + (mine === 1 ? \" on\" : \"\") + '\" data-v=\"1\" aria-pressed=\"' + (mine === 1) + '\" title=\"Like\">' + UP + \"<b>\" + (likes || 0) + \"</b></button>\" +\n      '<button type=\"button\" class=\"bl-rx-btn' + (mine === -1 ? \" on\" : \"\") + '\" data-v=\"-1\" aria-pressed=\"' + (mine === -1) + '\" title=\"Dislike\">' + DOWN + \"<b>\" + (dislikes || 0) + \"</b></button></div>\";\n  }\n  document.addEventListener(\"click\", function (e) {\n    var s = e.target.closest(\".bl-share\");\n    if (s) {\n      if (navigator.clipboard) navigator.clipboard.writeText(s.getAttribute(\"data-url\")).then(function () { s.innerHTML = both(\"Link copied\", \"Pautan disalin\"); });\n      return;\n    }\n    var b = e.target.closest(\".bl-rx-btn\");\n    if (!b) return;\n    var bar = b.closest(\".bl-rx\");\n    var v = parseInt(b.getAttribute(\"data-v\"), 10);\n    if (b.classList.contains(\"on\")) v = 0;\n    api(\"react\", { kind: bar.getAttribute(\"data-kind\"), id: parseInt(bar.getAttribute(\"data-id\"), 10), value: v }).then(function (d) {\n      var nb = document.createElement(\"div\");\n      nb.innerHTML = reactBar(bar.getAttribute(\"data-kind\"), bar.getAttribute(\"data-id\"), d.likes, d.dislikes, d.mine);\n      nb = nb.firstChild;\n      bar.parentNode.replaceChild(nb, bar);\n      if (d.already) nb.insertAdjacentHTML(\"afterend\", '<span class=\"bl-rx-err bl-rx-info\">' + both(\"You already reacted from this connection; your earlier choice was changed.\", \"Anda sudah memberi reaksi dari sambungan ini; pilihan anda sebelum ini telah ditukar.\") + \"</span>\");\n    }).catch(function (err) { bar.insertAdjacentHTML(\"afterend\", '<span class=\"bl-rx-err\">' + errText(err) + \"</span>\"); });\n  });\n\n  // ---- a post: reactions and comments ----\n  var box = document.querySelector(\".bl-comments\");\n  if (box) {\n    var postId = box.getAttribute(\"data-post\");\n    var list = box.querySelector(\".bl-comment-list\"), form = box.querySelector(\".bl-comment-form\");\n    var rx = document.querySelector(\".bl-react\");\n    var jumped = false, order = \"new\";\n    box.addEventListener(\"click\", function (e) {\n      var sb = e.target.closest(\"[data-sort]\");\n      if (sb && sb.getAttribute(\"data-sort\") !== order) { order = sb.getAttribute(\"data-sort\"); load(); }\n    });\n    var drawForm = function () {\n      if (!me) {\n        var nx = encodeURIComponent(location.pathname + \"#comments\");\n        form.innerHTML = '<div class=\"bl-join\"><span class=\"bl-join-ico\" aria-hidden=\"true\"><svg viewBox=\"0 0 24 24\"><path d=\"M4 5h16v11H9l-5 4z\"/></svg></span>' +\n          \"<div><strong>\" + both(\"Join the conversation\", \"Sertai perbualan\") + \"</strong><span>\" +\n          both(\"Sign in to comment. Liking and disliking works without an account.\", \"Log masuk untuk mengulas. Suka dan tidak suka boleh tanpa akaun.\") + \"</span></div>\" +\n          '<div class=\"bl-join-btns\"><a class=\"btn btn-light btn-small\" href=\"/account?next=' + nx + '\">' + both(\"Sign in\", \"Log masuk\") + \"</a>\" +\n          '<a class=\"btn btn-glass btn-small\" href=\"/account?mode=register&amp;next=' + nx + '\">' + both(\"Create account\", \"Buat akaun\") + \"</a></div></div>\";\n        return;\n      }\n      if (me.blocked_until) {\n        form.innerHTML = '<p class=\"bl-note bl-warn\">' + both(\"You cannot comment until \" + day(me.blocked_until) + \".\", \"Anda tidak boleh mengulas sehingga \" + day(me.blocked_until) + \".\") + \"</p>\";\n        return;\n      }\n      if (form.querySelector(\"textarea\")) return;\n      form.innerHTML = '<div class=\"bl-c-new\">' + avatar(me.avatar, me.avatar_url, 40, me.hue) + '<form><textarea maxlength=\"1000\" rows=\"3\" required placeholder=\"Write a comment\" data-placeholder-en=\"Write a comment\" data-placeholder-ms=\"Tulis ulasan\"></textarea>' +\n        '<div class=\"bl-c-actions\"><span class=\"bl-muted bl-count\">0 / 1000</span><button class=\"btn btn-light btn-small\" type=\"submit\">' + both(\"Comment\", \"Ulas\") + \"</button></div>\" +\n        '<p class=\"bl-msg\" aria-live=\"polite\"></p></form></div>';\n      var ta = form.querySelector(\"textarea\"), msg = form.querySelector(\".bl-msg\");\n      ta.placeholder = ms() ? \"Tulis ulasan\" : \"Write a comment\";\n      ta.addEventListener(\"input\", function () { form.querySelector(\".bl-count\").textContent = ta.value.length + \" / 1000\"; });\n      form.querySelector(\"form\").addEventListener(\"submit\", function (e) {\n        e.preventDefault();\n        msg.innerHTML = \"\";\n        api(\"posts/\" + postId + \"/comments\", { body: ta.value }).then(function () { ta.value = \"\"; form.querySelector(\".bl-count\").textContent = \"0 / 1000\"; load(); })\n          .catch(function (err) { msg.innerHTML = errText(err); if (err.data && err.data.blocked_until) { me.blocked_until = err.data.blocked_until; drawForm(); } });\n      });\n    };\n    var load = function () {\n      api(\"posts/\" + postId + \"/comments\").then(function (d) {\n        me = d.user;\n        showMe();\n        if (rx) rx.innerHTML = '<span class=\"bl-rx-label\">' + both(\"Was this helpful?\", \"Adakah ini membantu?\") + \"</span>\" + reactBar(\"post\", postId, d.post.likes, d.post.dislikes, d.post.mine);\n        drawForm();\n        var h = box.querySelector(\"h2\");\n        if (h) h.innerHTML = both(\"Comments\", \"Ulasan\") + ' <span class=\"bl-count-badge\">' + d.comments.length + \"</span>\" +\n          (d.comments.length > 1 ? '<span class=\"bl-sort\" role=\"group\"><button type=\"button\" data-sort=\"new\"' + (order === \"new\" ? ' class=\"on\"' : \"\") + \">\" + both(\"Newest\", \"Terbaharu\") + \"</button>\" +\n            '<button type=\"button\" data-sort=\"top\"' + (order === \"top\" ? ' class=\"on\"' : \"\") + \">\" + both(\"Top\", \"Teratas\") + \"</button></span>\" : \"\");\n        var ids = {}; d.comments.forEach(function (c) { ids[c.id] = 1; });\n        // A reply whose comment was deleted is shown on its own.\n        var tops = d.comments.filter(function (c) { return !c.parent_id || !ids[c.parent_id]; }), kids = {};\n        d.comments.forEach(function (c) { if (c.parent_id && ids[c.parent_id]) (kids[c.parent_id] = kids[c.parent_id] || []).push(c); });\n        if (order === \"top\") tops.sort(function (a, b) { return (b.likes - b.dislikes) - (a.likes - a.dislikes) || b.created_at - a.created_at; });\n        var one = function (c, reply) {\n          var gone = c.deleted_account, prof = gone || c.official ? \"\" : \"/u/\" + encodeURIComponent(c.username);\n          var name = c.official ? '<span class=\"bl-c-name\">Choutes Project</span><span class=\"bl-badge\" title=\"' + (ms() ? \"Penyelenggara\" : \"Maintainer\") + '\"><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M5 12.5l4.5 4.5L19 7.5\"/></svg>' + both(\"Official\", \"Rasmi\") + \"</span>\"\n            : gone ? both(\"Deleted account\", \"Akaun dipadam\") : '<a class=\"bl-c-name\" href=\"' + prof + '\">' + esc(c.display_name) + \"</a>\";\n          var pic = avatar(c.official ? \"official\" : gone ? null : c.avatar, gone ? null : c.avatar_url, reply ? 32 : 40, c.hue);\n          var mine = lang3();\n          return '<article class=\"bl-c' + (gone ? \" bl-c-gone\" : \"\") + (c.official ? \" bl-c-official\" : \"\") + (reply ? \" bl-c-reply\" : \"\") + '\" id=\"c' + c.id + '\" data-lang=\"' + esc(c.lang || \"en\") + '\">' +\n            (gone || c.official ? pic : '<a href=\"' + prof + '\" tabindex=\"-1\" aria-hidden=\"true\">' + pic + \"</a>\") + '<div class=\"bl-c-main\"><header><strong>' + name + \"</strong>\" +\n            (!gone && !c.official && c.display_name !== c.username ? ' <span class=\"bl-muted\">@' + esc(c.username) + \"</span>\" : \"\") +\n            (c.country ? \" \" + country(c.country) : \"\") + ' <span class=\"bl-muted\">\u00b7 <time data-ts=\"' + c.created_at + '\">' + when(c.created_at) + \"</time></span></header>\" +\n            '<p class=\"bl-c-text\">' + esc(c.body).replace(/\\n/g, \"<br>\") + \"</p>\" +\n            (c.lang && c.lang !== mine ? '<button type=\"button\" class=\"bl-tr\" data-id=\"' + c.id + '\">' + TRANSLATE + both(\"Translate to English\", \"Terjemah ke Bahasa Melayu\") + \"</button>\" : \"\") +\n            \"<footer>\" + reactBar(\"comment\", c.id, c.likes, c.dislikes, c.mine) +\n            '<button type=\"button\" class=\"bl-c-act bl-c-reply-btn\" data-id=\"' + c.id + '\" data-name=\"' + esc(c.official ? \"\" : c.username || \"\") + '\">' + REPLY + both(\"Reply\", \"Balas\") + \"</button>\" +\n            (c.own ? '<button type=\"button\" class=\"bl-c-act bl-c-del\" data-id=\"' + c.id + '\">' + TRASH + both(\"Delete\", \"Padam\") + \"</button>\"\n                   : c.official ? \"\" : '<button type=\"button\" class=\"bl-c-act bl-c-rep\" data-id=\"' + c.id + '\">' + FLAG + both(\"Report\", \"Lapor\") + \"</button>\") +\n            '</footer><div class=\"bl-rep-box\"></div><div class=\"bl-reply-box\"></div>' +\n            (!reply && kids[c.id] ? '<div class=\"bl-replies\">' + kids[c.id].sort(function (a, b) { return a.created_at - b.created_at; }).map(function (k) { return one(k, true); }).join(\"\") + \"</div>\" : \"\") +\n            \"</div></article>\";\n        };\n        list.innerHTML = tops.length ? tops.map(function (c) { return one(c, false); }).join(\"\") : '<div class=\"bl-empty-c\"><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M4 5h16v11H9l-5 4z\"/></svg><strong>' + both(\"No comments yet\", \"Belum ada ulasan\") + \"</strong><span>\" + both(\"Be the first to say what you think.\", \"Jadilah yang pertama memberi pendapat.\") + \"</span></div>\";\n        if (!jumped && location.hash.length > 1) { jumped = true; var tg = document.getElementById(location.hash.slice(1)); if (tg) tg.scrollIntoView(); }\n      }).catch(function () { list.innerHTML = '<p class=\"bl-muted\">' + both(\"The comments cannot be loaded right now.\", \"Ulasan tidak dapat dimuatkan sekarang.\") + \"</p>\"; });\n    };\n    var REASONS = [[\"spam\", \"Spam or advertising\", \"Spam atau iklan\"], [\"rude\", \"Rude, hateful, or harassing\", \"Kasar, kebencian atau gangguan\"],\n      [\"false\", \"False or misleading\", \"Palsu atau mengelirukan\"], [\"offtopic\", \"Not about the post\", \"Bukan tentang hantaran\"], [\"other\", \"Something else\", \"Lain-lain\"]];\n    list.addEventListener(\"click\", function (e) {\n      var tr = e.target.closest(\".bl-tr\");\n      if (tr) {\n        var txt = tr.parentNode.querySelector(\".bl-c-text\");\n        if (tr.getAttribute(\"data-orig\") !== null) {\n          txt.innerHTML = tr.getAttribute(\"data-orig\"); tr.removeAttribute(\"data-orig\");\n          tr.innerHTML = TRANSLATE + both(\"Translate to English\", \"Terjemah ke Bahasa Melayu\");\n          return;\n        }\n        tr.disabled = true;\n        api(\"comments/\" + tr.getAttribute(\"data-id\") + \"/translate?to=\" + lang3()).then(function (d) {\n          tr.setAttribute(\"data-orig\", txt.innerHTML);\n          txt.innerHTML = esc(d.text).replace(/\\n/g, \"<br>\");\n          tr.innerHTML = TRANSLATE + both(\"Translated by Workers AI \u00b7 Show the original\", \"Diterjemah oleh Workers AI \u00b7 Tunjuk asal\");\n        }).catch(function (err) { tr.insertAdjacentHTML(\"afterend\", '<span class=\"bl-rx-err\">' + errText(err) + \"</span>\"); }).then(function () { tr.disabled = false; });\n        return;\n      }\n      var rp = e.target.closest(\".bl-c-reply-btn\");\n      if (rp) {\n        var host = rp.closest(\".bl-c-main\").querySelector(\".bl-reply-box\");\n        if (host.innerHTML) { host.innerHTML = \"\"; return; }\n        if (!me) {\n          host.innerHTML = '<p class=\"bl-note\">' + both(\"Sign in to reply.\", \"Log masuk untuk membalas.\") + ' <a href=\"/account?next=' + here() + '\">' + both(\"Sign in\", \"Log masuk\") + \"</a></p>\";\n          return;\n        }\n        if (me.blocked_until) { host.innerHTML = '<p class=\"bl-note bl-warn\">' + both(\"You cannot comment until \" + day(me.blocked_until) + \".\", \"Anda tidak boleh mengulas sehingga \" + day(me.blocked_until) + \".\") + \"</p>\"; return; }\n        var at = rp.getAttribute(\"data-name\");\n        host.innerHTML = '<form class=\"bl-reply-form\">' + avatar(me.avatar, me.avatar_url, 32, me.hue) + '<div><textarea maxlength=\"1000\" rows=\"2\" required></textarea>' +\n          '<div class=\"bl-c-actions\"><button type=\"button\" class=\"btn btn-ghost btn-small bl-rep-cancel\">' + both(\"Cancel\", \"Batal\") + '</button><button class=\"btn btn-light btn-small\" type=\"submit\">' + both(\"Reply\", \"Balas\") + \"</button></div>\" +\n          '<p class=\"bl-msg\" aria-live=\"polite\"></p></div></form>';\n        var rf = host.querySelector(\"form\"), rta = rf.querySelector(\"textarea\");\n        rta.placeholder = ms() ? \"Tulis balasan\" : \"Write a reply\";\n        if (at && at !== me.username) rta.value = \"@\" + at + \" \";\n        rta.focus();\n        rf.querySelector(\".bl-rep-cancel\").addEventListener(\"click\", function () { host.innerHTML = \"\"; });\n        rf.addEventListener(\"submit\", function (ev) {\n          ev.preventDefault();\n          api(\"posts/\" + postId + \"/comments\", { body: rta.value, parent_id: parseInt(rp.getAttribute(\"data-id\"), 10) }).then(function (r) { jumped = false; location.hash = \"c\" + r.id; load(); })\n            .catch(function (err) { rf.querySelector(\".bl-msg\").innerHTML = errText(err); if (err.data && err.data.blocked_until) { me.blocked_until = err.data.blocked_until; drawForm(); } });\n        });\n        return;\n      }\n      var rb = e.target.closest(\".bl-c-rep\");\n      if (rb) {\n        var boxr = rb.closest(\".bl-c-main\").querySelector(\".bl-rep-box\");\n        if (boxr.innerHTML) { boxr.innerHTML = \"\"; return; }\n        if (!me) {\n          boxr.innerHTML = '<p class=\"bl-note\">' + both(\"Sign in to report a comment.\", \"Log masuk untuk melaporkan ulasan.\") + ' <a href=\"/account?next=' + here() + '\">' + both(\"Sign in\", \"Log masuk\") + \"</a></p>\";\n          return;\n        }\n        boxr.innerHTML = '<form class=\"bl-rep\"><strong>' + both(\"Report this comment\", \"Laporkan ulasan ini\") + \"</strong>\" +\n          '<p class=\"bl-hint\">' + both(\"Only the maintainer sees reports. The writer is not told who reported.\", \"Hanya penyelenggara melihat laporan. Penulis tidak diberitahu siapa yang melapor.\") + \"</p>\" +\n          REASONS.map(function (r, i) { return '<label class=\"bl-check\"><input type=\"radio\" name=\"reason\" value=\"' + r[0] + '\"' + (i === 0 ? \" checked\" : \"\") + \"> \" + both(r[1], r[2]) + \"</label>\"; }).join(\"\") +\n          '<textarea name=\"note\" maxlength=\"300\" rows=\"2\" placeholder=\"More details (optional)\" data-placeholder-en=\"More details (optional)\" data-placeholder-ms=\"Butiran lanjut (pilihan)\"></textarea>' +\n          '<div class=\"bl-rep-actions\"><button type=\"button\" class=\"btn btn-ghost btn-small bl-rep-cancel\">' + both(\"Cancel\", \"Batal\") + '</button><button type=\"submit\" class=\"btn btn-light btn-small\">' + both(\"Send the report\", \"Hantar laporan\") + \"</button></div>\" +\n          '<p class=\"bl-msg\" aria-live=\"polite\"></p></form>';\n        var fr = boxr.querySelector(\"form\");\n        fr.note.placeholder = ms() ? \"Butiran lanjut (pilihan)\" : \"More details (optional)\";\n        fr.querySelector(\".bl-rep-cancel\").addEventListener(\"click\", function () { boxr.innerHTML = \"\"; });\n        fr.addEventListener(\"submit\", function (ev) {\n          ev.preventDefault();\n          var mm = fr.querySelector(\".bl-msg\");\n          api(\"comments/\" + rb.getAttribute(\"data-id\") + \"/report\", { reason: fr.querySelector(\"input[name=reason]:checked\").value, note: fr.note.value }).then(function (d) {\n            boxr.innerHTML = '<p class=\"bl-note bl-ok\">' + (d.already ? both(\"You reported this comment already. Thank you.\", \"Anda sudah melaporkan ulasan ini. Terima kasih.\") : both(\"Thank you. The maintainer will look at it.\", \"Terima kasih. Penyelenggara akan menelitinya.\")) + \"</p>\";\n            rb.disabled = true;\n          }).catch(function (err) { mm.innerHTML = errText(err); });\n        });\n        return;\n      }\n      var b = e.target.closest(\".bl-c-del\");\n      if (!b) return;\n      if (!b.getAttribute(\"data-sure\")) { b.setAttribute(\"data-sure\", \"1\"); b.innerHTML = TRASH + both(\"Delete for good?\", \"Padam terus?\"); b.classList.add(\"sure\"); return; }\n      api(\"comments/\" + b.getAttribute(\"data-id\") + \"/delete\", {}).then(load);\n    });\n    load();\n  }\n\n  // ---- the account page ----\n  var acc = document.getElementById(\"bl-account\");\n  if (acc) {\n    var next = new URLSearchParams(location.search).get(\"next\");\n    if (!next || next.charAt(0) !== \"/\" || next.charAt(1) === \"/\") next = \"/\";\n    var site = acc.getAttribute(\"data-turnstile\"), widget = null, avatars = { poses: [], colours: [] };\n    var EYE = '<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z\"/><circle cx=\"12\" cy=\"12\" r=\"3\"/></svg>';\n    var field = function (name, en, m, type, extra, hint) {\n      var input = '<input name=\"' + name + '\" type=\"' + (type || \"text\") + '\" ' + (extra || \"\") + \">\";\n      if (type === \"password\") input = '<span class=\"bl-pw\">' + input + '<button type=\"button\" class=\"bl-eye\" aria-label=\"Show the password\" title=\"Show the password\">' + EYE + \"</button></span>\";\n      return '<label class=\"bl-fld\"><span class=\"bl-lbl\">' + both(en, m) + \"</span>\" + input + (hint ? '<span class=\"bl-hint\">' + hint + \"</span>\" : \"\") + \"</label>\";\n    };\n    var pw = function (name, en, m, auto, hint) { return field(name, en, m, \"password\", 'required maxlength=\"128\" autocomplete=\"' + auto + '\"', hint); };\n    var METER = '<div class=\"bl-meter\" aria-hidden=\"true\"><i></i><i></i><i></i><i></i></div><span class=\"bl-hint bl-meter-text\">' +\n      both(\"At least 10 characters; not your username.\", \"Sekurang-kurangnya 10 aksara; bukan nama pengguna anda.\") + \"</span>\";\n    var KEYIN = 'required spellcheck=\"false\" autocomplete=\"off\" placeholder=\"XXXX-XXXX-\u2026\"';\n    var PW_RULE = '<p class=\"bl-hint\">' + both(\"At least 10 characters. Not your username, not an easy one, and not one used on other websites.\", \"Sekurang-kurangnya 10 aksara. Bukan nama pengguna anda, bukan yang mudah, dan bukan yang digunakan di laman web lain.\") + \"</p>\";\n    var SAME = both(\"The two passwords are not the same.\", \"Dua kata laluan itu tidak sama.\");\n    var msgOf = function (f) { return f.querySelector(\".bl-msg\"); };\n    var layout = function (signed) { var a = document.getElementById(\"bl-auth\"); if (a) a.classList.toggle(\"signed\", !!signed); };\n    // Show or hide a password; the strength of a new password.\n    acc.addEventListener(\"click\", function (e) {\n      var b = e.target.closest(\".bl-eye\");\n      if (!b) return;\n      var i = b.parentNode.querySelector(\"input\"), show = i.type === \"password\";\n      i.type = show ? \"text\" : \"password\";\n      b.classList.toggle(\"on\", show);\n      b.setAttribute(\"aria-label\", show ? \"Hide the password\" : \"Show the password\");\n    });\n    acc.addEventListener(\"input\", function (e) {\n      var i = e.target;\n      if (!i.form || (i.name !== \"password\" && i.name !== \"new_password\") || !i.form.querySelector(\".bl-meter\")) return;\n      var v = i.value, s = 0;\n      if (v.length >= 10) s++;\n      if (v.length >= 14) s++;\n      if (/[a-z]/.test(v) && /[A-Z]/.test(v)) s++;\n      if (/\\d/.test(v) && /[^A-Za-z0-9]/.test(v)) s++;\n      if (v.length < 10) s = v.length ? 1 : 0;\n      var meter = i.form.querySelector(\".bl-meter\"), text = i.form.querySelector(\".bl-meter-text\");\n      meter.setAttribute(\"data-s\", s);\n      text.innerHTML = !v.length ? both(\"At least 10 characters; not your username.\", \"Sekurang-kurangnya 10 aksara; bukan nama pengguna anda.\")\n        : v.length < 10 ? both(\"Too short\", \"Terlalu pendek\") : s <= 2 ? both(\"Fair: a longer one is safer\", \"Sederhana: yang lebih panjang lebih selamat\") : s === 3 ? both(\"Good\", \"Baik\") : both(\"Strong\", \"Kuat\");\n    });\n\n    var signedOut = function (mode, note) {\n      mode = mode || \"login\";\n      widget = null;\n      layout(false);\n      var tab = function (k, en, m) { return '<button type=\"button\" role=\"tab\" data-mode=\"' + k + '\" aria-selected=\"' + (mode === k) + '\"' + (mode === k ? ' class=\"on\"' : \"\") + \">\" + both(en, m) + \"</button>\"; };\n      var go = function (k, en, m) { return '<button type=\"button\" class=\"linklike\" data-mode=\"' + k + '\">' + both(en, m) + \"</button>\"; };\n      var head, form, foot;\n      if (mode === \"login\") {\n        head = [\"Welcome back\", \"Selamat kembali\", \"Sign in with your username or e-mail address, and your password.\", \"Log masuk dengan nama pengguna atau alamat e-mel, dan kata laluan anda.\"];\n        form = field(\"username\", \"Username or e-mail\", \"Nama pengguna atau e-mel\", \"text\", 'autocomplete=\"username\" autocapitalize=\"none\" spellcheck=\"false\" required maxlength=\"120\"') +\n          pw(\"password\", \"Password\", \"Kata laluan\", \"current-password\") +\n          '<div class=\"bl-ts\"></div><button class=\"btn btn-light bl-block\" type=\"submit\">' + both(\"Sign in\", \"Log masuk\") + \"</button>\";\n        foot = '<p>' + both(\"No account yet?\", \"Belum ada akaun?\") + \" \" + go(\"register\", \"Create one\", \"Buat akaun\") + \"</p><p>\" + go(\"recover\", \"Forgot the password?\", \"Lupa kata laluan?\") + \"</p>\" +\n          '<p class=\"bl-hint\">' + both(\"An account made before passwords came signs in once with its token in the password field, then sets a password.\", \"Akaun yang dibuat sebelum ada kata laluan log masuk sekali dengan tokennya di ruangan kata laluan, kemudian menetapkan kata laluan.\") + \"</p>\";\n      } else if (mode === \"register\") {\n        head = [\"Create your account\", \"Buat akaun anda\", \"It takes a few seconds. The e-mail address is optional.\", \"Hanya beberapa saat. Alamat e-mel adalah pilihan.\"];\n        form = field(\"username\", \"Username\", \"Nama pengguna\", \"text\", 'autocomplete=\"username\" autocapitalize=\"none\" required maxlength=\"20\" pattern=\"[a-zA-Z0-9_]{3,20}\"',\n            both(\"3 to 20 letters, digits, or _. It cannot be changed later; your display name can.\", \"3 hingga 20 huruf, digit atau _. Ia tidak boleh ditukar kemudian; nama paparan boleh.\")) +\n          field(\"email\", \"E-mail (optional)\", \"E-mel (pilihan)\", \"email\", 'autocomplete=\"email\" autocapitalize=\"none\" spellcheck=\"false\" maxlength=\"120\"',\n            both(\"Only to sign in when you forget your username. Never shown, and no mail is sent.\", \"Hanya untuk log masuk apabila anda lupa nama pengguna. Tidak dipaparkan, dan tiada e-mel dihantar.\")) +\n          pw(\"password\", \"Password\", \"Kata laluan\", \"new-password\", METER) + pw(\"password2\", \"Password again\", \"Kata laluan sekali lagi\", \"new-password\") +\n          '<div class=\"bl-agree\">' +\n          '<label class=\"bl-check bl-check-top\"><input type=\"checkbox\" name=\"agree\" required><span>' +\n            both('I have read and agree to the <a href=\"https://choutes.com/terms.html#news\" target=\"_blank\" rel=\"noopener\">Terms of Use</a>, including the rules for comments, and the <a href=\"https://choutes.com/privacy.html#news\" target=\"_blank\" rel=\"noopener\">Privacy Policy</a>.',\n                 'Saya telah membaca dan bersetuju dengan <a href=\"https://choutes.com/terms.html#news\" target=\"_blank\" rel=\"noopener\">Terma Penggunaan</a>, termasuk peraturan ulasan, dan <a href=\"https://choutes.com/privacy.html#news\" target=\"_blank\" rel=\"noopener\">Dasar Privasi</a>.') + \"</span></label>\" +\n          '<label class=\"bl-check bl-check-top\"><input type=\"checkbox\" name=\"age\" required><span>' +\n            both(\"I am 13 years old or older.\", \"Saya berumur 13 tahun atau lebih.\") + \"</span></label></div>\" +\n          '<div class=\"bl-ts\"></div><button class=\"btn btn-light bl-block\" type=\"submit\">' + both(\"Create account\", \"Buat akaun\") + \"</button>\";\n        foot = \"<p>\" + both(\"Already have an account?\", \"Sudah ada akaun?\") + \" \" + go(\"login\", \"Sign in\", \"Log masuk\") + \"</p>\";\n      } else {\n        head = [\"Set a new password\", \"Tetapkan kata laluan baharu\", \"With the recovery key that was shown when the account was made (for an older account: its token).\", \"Dengan kunci pemulihan yang ditunjukkan semasa akaun dibuat (untuk akaun lama: tokennya).\"];\n        form = field(\"username\", \"Username or e-mail\", \"Nama pengguna atau e-mel\", \"text\", 'autocomplete=\"username\" autocapitalize=\"none\" spellcheck=\"false\" required maxlength=\"120\"') +\n          field(\"key\", \"Recovery key\", \"Kunci pemulihan\", \"text\", KEYIN) +\n          pw(\"new_password\", \"New password\", \"Kata laluan baharu\", \"new-password\", METER) + pw(\"new_password2\", \"New password again\", \"Kata laluan baharu sekali lagi\", \"new-password\") +\n          '<div class=\"bl-ts\"></div><button class=\"btn btn-light bl-block\" type=\"submit\">' + both(\"Set the new password\", \"Tetapkan kata laluan baharu\") + \"</button>\";\n        foot = \"<p>\" + both(\"Remembered it?\", \"Sudah ingat?\") + \" \" + go(\"login\", \"Sign in\", \"Log masuk\") + \"</p>\";\n      }\n      acc.innerHTML = '<div class=\"bl-card bl-auth-card\">' + (note ? '<p class=\"bl-ok bl-alert\">' + note + \"</p>\" : \"\") +\n        '<div class=\"bl-seg\" role=\"tablist\">' + tab(\"login\", \"Sign in\", \"Log masuk\") + tab(\"register\", \"Create account\", \"Buat akaun\") + tab(\"recover\", \"Reset password\", \"Set semula\") + \"</div>\" +\n        '<div class=\"bl-card-head\"><h1>' + both(head[0], head[1]) + \"</h1><p>\" + both(head[2], head[3]) + \"</p></div>\" +\n        '<form id=\"bl-form\" novalidate>' + form + '<p class=\"bl-msg\" aria-live=\"polite\"></p></form>' +\n        '<div class=\"bl-card-foot\">' + foot + \"</div></div>\";\n      acc.querySelectorAll(\"[data-mode]\").forEach(function (b) { b.addEventListener(\"click\", function () { signedOut(b.getAttribute(\"data-mode\")); }); });\n      var f = acc.querySelector(\"#bl-form\"), m = msgOf(f);\n      if (site) {\n        var tries = 0, wait = setInterval(function () {\n          if (!window.turnstile && ++tries < 50) return;\n          clearInterval(wait);\n          if (window.turnstile && widget === null && f.isConnected)\n            widget = window.turnstile.render(f.querySelector(\".bl-ts\"), { sitekey: site, theme: root.getAttribute(\"data-theme\") === \"light\" ? \"light\" : \"dark\", language: lang3() === \"zh\" ? \"zh-cn\" : lang3(), size: \"flexible\", action: mode, \"refresh-expired\": \"auto\" });\n        }, 200);\n      }\n      var busy = function (on) { var b = f.querySelector(\"button[type=submit]\"); b.disabled = on; b.classList.toggle(\"is-busy\", on); };\n      f.addEventListener(\"submit\", function (e) {\n        e.preventDefault();\n        m.innerHTML = \"\";\n        var empty = [].filter.call(f.querySelectorAll(\"input[required]\"), function (i) { return i.type !== \"checkbox\" && !i.value.trim(); })[0];\n        if (empty) { m.innerHTML = both(\"Fill in every field.\", \"Isi setiap ruangan.\"); empty.focus(); return; }\n        var unticked = [].filter.call(f.querySelectorAll(\"input[type=checkbox][required]\"), function (i) { return !i.checked; })[0];\n        if (unticked) { m.innerHTML = both(\"Tick both boxes to create the account.\", \"Tandakan kedua-dua kotak untuk membuat akaun.\"); unticked.focus(); return; }\n        var ts = site && window.turnstile && widget !== null ? window.turnstile.getResponse(widget) : \"\";\n        if (site && !ts) { m.innerHTML = both(\"Wait for the check that you are a person to finish, then try again.\", \"Tunggu semakan bahawa anda manusia selesai, kemudian cuba lagi.\"); return; }\n        var fail = function (err) { busy(false); m.innerHTML = errText(err); if (window.turnstile && widget !== null) window.turnstile.reset(widget); };\n        if (mode === \"login\") {\n          busy(true);\n          api(\"login\", { username: f.username.value, password: f.password.value, turnstile: ts }).then(function (d) {\n            if (d.user && !d.user.has_password) start(); else location.href = next;\n          }).catch(fail);\n        } else if (mode === \"register\") {\n          if (f.password.value !== f.password2.value) { m.innerHTML = SAME; return; }\n          busy(true);\n          api(\"register\", { username: f.username.value, email: f.email.value, password: f.password.value, agree: f.agree.checked, age: f.age.checked, turnstile: ts }).then(function (d) { showKey(d.username, d.recovery_key, true); }).catch(fail);\n        } else {\n          if (f.new_password.value !== f.new_password2.value) { m.innerHTML = SAME; return; }\n          busy(true);\n          api(\"recover\", { username: f.username.value, key: f.key.value, new_password: f.new_password.value, turnstile: ts }).then(function () { location.href = next; }).catch(fail);\n        }\n      });\n      var first = f.querySelector(\"input\");\n      if (first && window.matchMedia(\"(min-width: 900px)\").matches) first.focus();\n    };\n\n    var showKey = function (username, key, fresh) {\n      layout(false);\n      acc.innerHTML = '<div class=\"bl-card bl-auth-card bl-token\"><div class=\"bl-card-head\"><span class=\"bl-ico big ok\">' +\n        '<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M5 12.5l4.5 4.5L19 7.5\"/></svg></span><h1>' +\n        (fresh ? both(\"Your account is ready\", \"Akaun anda sudah sedia\") : both(\"Your new recovery key\", \"Kunci pemulihan baharu anda\")) + \"</h1><p>\" +\n        both(\"Username:\", \"Nama pengguna:\") + \" <strong>\" + esc(username) + \"</strong></p></div>\" +\n        '<div class=\"bl-alert bl-alert-warn\">' + both(\"This is your recovery key. If you forget your password, it is the only way back into the account. Save it now in a password manager or write it down: it is shown only this once, and nobody can send it to you.\",\n          \"Ini kunci pemulihan anda. Jika anda lupa kata laluan, ini satu-satunya cara untuk masuk semula ke akaun. Simpan sekarang dalam pengurus kata laluan atau tulis: ia ditunjukkan sekali ini sahaja, dan tiada sesiapa boleh menghantarnya kepada anda.\") + \"</div>\" +\n        '<div class=\"bl-keybox\"><code>' + esc(key) + '</code><button type=\"button\" class=\"btn btn-glass btn-small copy\" data-copy=\"' + esc(key) + '\">' + both(\"Copy\", \"Salin\") + \"</button></div>\" +\n        (fresh ? \"\" : '<p class=\"bl-hint\">' + both(\"The old recovery key does not work any more.\", \"Kunci pemulihan lama tidak berfungsi lagi.\") + \"</p>\") +\n        '<label class=\"bl-check\"><input type=\"checkbox\" id=\"bl-saved\"> ' + both(\"I have saved my recovery key.\", \"Saya sudah menyimpan kunci pemulihan saya.\") + \"</label>\" +\n        '<button class=\"btn btn-light bl-block\" type=\"button\" id=\"bl-continue\" disabled>' + both(\"Continue\", \"Teruskan\") + \"</button></div>\";\n      var c = acc.querySelector(\"#bl-continue\");\n      acc.querySelector(\"#bl-saved\").addEventListener(\"change\", function (e) { c.disabled = !e.target.checked; });\n      acc.querySelector(\".copy\").addEventListener(\"click\", function (e) {\n        var t = e.currentTarget;\n        if (navigator.clipboard) navigator.clipboard.writeText(t.getAttribute(\"data-copy\")).then(function () { t.innerHTML = both(\"Copied\", \"Disalin\"); });\n      });\n      c.addEventListener(\"click\", function () { if (fresh && next !== \"/\") location.href = next; else start(); });\n    };\n\n    var signedIn = function (note) {\n      layout(true);\n\n      var setPw = !me.has_password;\n      acc.innerHTML =\n        '<div class=\"bl-panel bl-me-panel\"><div class=\"bl-me\">' + avatar(me.avatar, me.avatar_url, 64, me.hue) + \"<div><strong>\" + esc(me.display_name) + '</strong><span class=\"bl-muted\">@' + esc(me.username) +\n        \" \u00b7 \" + both(\"member since \" + day(me.created_at), \"ahli sejak \" + day(me.created_at)) + \"</span></div>\" +\n        '<div class=\"bl-me-actions\"><a class=\"btn btn-glass btn-small\" href=\"' + esc(next) + '\">' + both(\"Back to the news\", \"Kembali ke berita\") + '</a><button type=\"button\" class=\"btn btn-glass btn-small\" id=\"bl-logout\">' + both(\"Sign out\", \"Log keluar\") + \"</button></div></div>\" +\n        (me.blocked_until ? '<p class=\"bl-warn\">' + both(\"You cannot comment until \" + day(me.blocked_until) + \".\", \"Anda tidak boleh mengulas sehingga \" + day(me.blocked_until) + \".\") + \"</p>\" : \"\") +\n        (note ? '<p class=\"bl-ok\">' + note + \"</p>\" : \"\") + \"</div>\" +\n        (setPw ? '<form class=\"bl-panel bl-urgent\" id=\"bl-setpw\"><h2>' + both(\"Set a password\", \"Tetapkan kata laluan\") + \"</h2>\" +\n          '<p class=\"bl-muted small\">' + both(\"Your account was made with a token. From now on you sign in with a password; the token stays your recovery key.\", \"Akaun anda dibuat dengan token. Mulai sekarang anda log masuk dengan kata laluan; token kekal sebagai kunci pemulihan anda.\") + \"</p>\" +\n          field(\"current\", \"Token\", \"Token\", \"text\", KEYIN) +\n          pw(\"new_password\", \"New password\", \"Kata laluan baharu\", \"new-password\") + pw(\"new_password2\", \"New password again\", \"Kata laluan baharu sekali lagi\", \"new-password\") + PW_RULE +\n          '<button class=\"btn btn-light\" type=\"submit\">' + both(\"Set the password\", \"Tetapkan kata laluan\") + '</button><p class=\"bl-msg\" aria-live=\"polite\"></p></form>' : \"\") +\n        '<form class=\"bl-panel\" id=\"bl-profile\"><h2>' + both(\"Profile\", \"Profil\") + \"</h2>\" +\n        \"<label>\" + both(\"Display name\", \"Nama paparan\") + '<input name=\"display_name\" maxlength=\"32\" value=\"' + esc(me.display_name) + '\"></label>' +\n        \"<label>\" + both(\"E-mail (optional)\", \"E-mel (pilihan)\") + '<input name=\"email\" type=\"email\" maxlength=\"120\" autocomplete=\"email\" spellcheck=\"false\" value=\"' + esc(me.email || \"\") + '\">' +\n        '<span class=\"bl-hint\">' + both(\"Lets you sign in with it instead of the username. Never shown to others; no mail is sent.\", \"Membolehkan anda log masuk dengannya dan bukannya nama pengguna. Tidak dipaparkan kepada orang lain; tiada e-mel dihantar.\") + \"</span></label>\" +\n        \"<label>\" + both(\"Bio\", \"Bio\") + '<textarea name=\"bio\" maxlength=\"160\" rows=\"3\" placeholder=\"A few words about you\" data-placeholder-en=\"A few words about you\" data-placeholder-ms=\"Sedikit tentang anda\">' + esc(me.bio || \"\") + \"</textarea>\" +\n        '<span class=\"bl-hint\"><span class=\"bl-bio-count\">' + (me.bio || \"\").length + \"</span> / 160 \u00b7 \" + both(\"No links. Shown on your profile.\", \"Tiada pautan. Dipaparkan di profil anda.\") + \"</span></label>\" +\n        \"<label>\" + both(\"Gender\", \"Jantina\") + '<select name=\"gender\"><option value=\"\">' + (ms() ? \"Tidak dinyatakan\" : \"Not said\") + '</option><option value=\"male\"' + (me.gender === \"male\" ? \" selected\" : \"\") + \">\" + (ms() ? \"Lelaki\" : \"Male\") +\n        '</option><option value=\"female\"' + (me.gender === \"female\" ? \" selected\" : \"\") + \">\" + (ms() ? \"Perempuan\" : \"Female\") + \"</option></select>\" +\n        '<span class=\"bl-hint\">' + both(\"Optional. When chosen, it is shown on your profile.\", \"Pilihan. Jika dipilih, ia dipaparkan di profil anda.\") + \"</span></label>\" +\n        \"<fieldset><legend>\" + both(\"Picture\", \"Gambar\") + '</legend><div class=\"bl-pic-row\">' + avatar(me.avatar, me.avatar_url, 72, me.hue) + \"<div>\" +\n        '<p class=\"bl-muted small\">' + (me.avatar_url ? both(\"Your own picture.\", \"Gambar anda sendiri.\") : both(\"Without a picture of your own, your account has its own colour that no account next to it has.\", \"Tanpa gambar sendiri, akaun anda mempunyai warna tersendiri yang tiada pada akaun lain di sebelahnya.\")) + \"</p>\" +\n        '<div class=\"bl-upload\"><label class=\"btn btn-glass btn-small\" for=\"bl-file\">' + (me.avatar_url ? both(\"Upload another picture\", \"Muat naik gambar lain\") : both(\"Upload a picture\", \"Muat naik gambar\")) + '</label><input type=\"file\" id=\"bl-file\" accept=\"image/png,image/jpeg,image/webp\" hidden>' +\n        (me.avatar_url ? '<button type=\"button\" class=\"btn btn-ghost btn-small\" id=\"bl-nopic\">' + both(\"Remove the picture\", \"Buang gambar\") + \"</button>\" : \"\") +\n        '<span class=\"bl-muted small\">' + both(\"PNG, JPEG, or WebP, at most 500 KB.\", \"PNG, JPEG atau WebP, paling besar 500 KB.\") + \"</span></div></div></div></fieldset>\" +\n        '<button class=\"btn btn-light\" type=\"submit\">' + both(\"Save\", \"Simpan\") + '</button><p class=\"bl-msg\" aria-live=\"polite\"></p></form>' +\n        (setPw ? \"\" : '<form class=\"bl-panel\" id=\"bl-pw\"><h2>' + both(\"Password\", \"Kata laluan\") + \"</h2>\" +\n          pw(\"current\", \"Current password\", \"Kata laluan semasa\", \"current-password\") +\n          pw(\"new_password\", \"New password\", \"Kata laluan baharu\", \"new-password\") + pw(\"new_password2\", \"New password again\", \"Kata laluan baharu sekali lagi\", \"new-password\") + PW_RULE +\n          '<p class=\"bl-muted small\">' + both(\"Changing it signs out your other devices.\", \"Menukarnya melog keluar peranti anda yang lain.\") + \"</p>\" +\n          '<button class=\"btn btn-light\" type=\"submit\">' + both(\"Change the password\", \"Tukar kata laluan\") + '</button><p class=\"bl-msg\" aria-live=\"polite\"></p></form>' +\n          '<form class=\"bl-panel\" id=\"bl-key\"><h2>' + both(\"Recovery key\", \"Kunci pemulihan\") + \"</h2>\" +\n          '<p class=\"bl-muted small\">' + both(\"Lost your recovery key? Make a new one; the old one stops working.\", \"Hilang kunci pemulihan? Buat yang baharu; yang lama berhenti berfungsi.\") + \"</p>\" +\n          pw(\"password\", \"Password\", \"Kata laluan\", \"current-password\") +\n          '<button class=\"btn btn-glass\" type=\"submit\">' + both(\"Make a new recovery key\", \"Buat kunci pemulihan baharu\") + '</button><p class=\"bl-msg\" aria-live=\"polite\"></p></form>') +\n        '<form class=\"bl-panel bl-danger-panel\" id=\"bl-delete\"><h2>' + both(\"Delete the account\", \"Padam akaun\") + \"</h2>\" +\n        '<p class=\"bl-muted small\">' + both(\"An account that is not used for 30 days is deleted by itself. You can also delete it now.\", \"Akaun yang tidak digunakan selama 30 hari dipadam dengan sendirinya. Anda juga boleh memadamnya sekarang.\") + \"</p>\" +\n        (me.has_password ? pw(\"password\", \"Password\", \"Kata laluan\", \"current-password\") : field(\"password\", \"Token\", \"Token\", \"text\", KEYIN)) +\n        '<label class=\"bl-check\"><input type=\"checkbox\" name=\"remove_comments\"> ' + both(\"Also delete all my comments (otherwise they stay, shown as \u201cDeleted account\u201d).\", \"Padam juga semua ulasan saya (jika tidak, ia kekal, ditunjukkan sebagai \u201cAkaun dipadam\u201d).\") + \"</label>\" +\n        '<button class=\"btn btn-danger\" type=\"submit\">' + both(\"Delete my account\", \"Padam akaun saya\") + '</button><p class=\"bl-msg\" aria-live=\"polite\"></p></form>';\n\n      var q = function (s) { return acc.querySelector(s); };\n      q(\"#bl-logout\").addEventListener(\"click\", function () { api(\"logout\", {}).then(function () { me = null; showMe(); signedOut(); }); });\n      var sp = q(\"#bl-setpw\");\n      if (sp) sp.addEventListener(\"submit\", function (e) {\n        e.preventDefault();\n        var m = msgOf(sp); m.innerHTML = \"\";\n        if (sp.new_password.value !== sp.new_password2.value) { m.innerHTML = SAME; return; }\n        api(\"password\", { current: sp.current.value, new_password: sp.new_password.value }).then(function () { me.has_password = true; signedIn(both(\"The password is set.\", \"Kata laluan sudah ditetapkan.\")); })\n          .catch(function (err) { m.innerHTML = errText(err); });\n      });\n      var f = q(\"#bl-profile\");\n      f.bio.placeholder = ms() ? \"Sedikit tentang anda\" : \"A few words about you\";\n      f.bio.addEventListener(\"input\", function () { f.querySelector(\".bl-bio-count\").textContent = f.bio.value.length; });\n      f.addEventListener(\"submit\", function (e) {\n        e.preventDefault();\n        var m = msgOf(f); m.innerHTML = \"\";\n        api(\"profile\", { display_name: f.display_name.value, email: f.email.value, bio: f.bio.value, gender: f.gender.value }).then(function (d) { me = d.user; showMe(); signedIn(both(\"Saved.\", \"Disimpan.\")); })\n          .catch(function (err) { m.innerHTML = errText(err); });\n      });\n      var np = q(\"#bl-nopic\");\n      if (np) np.addEventListener(\"click\", function () {\n        api(\"profile\", { display_name: f.display_name.value, email: f.email.value, bio: f.bio.value, gender: f.gender.value, remove_picture: true })\n          .then(function (d) { me = d.user; showMe(); signedIn(both(\"The picture is removed.\", \"Gambar sudah dibuang.\")); }).catch(function (err) { msgOf(f).innerHTML = errText(err); });\n      });\n      q(\"#bl-file\").addEventListener(\"change\", function (e) {\n        var file = e.target.files[0], m = msgOf(f);\n        m.innerHTML = \"\";\n        if (!file) return;\n        if (!/^image\\/(png|jpeg|webp)$/.test(file.type)) { m.innerHTML = both(\"PNG, JPEG, or WebP only.\", \"PNG, JPEG atau WebP sahaja.\"); return; }\n        if (file.size > 500 * 1024) { var kb = Math.round(file.size / 1024); m.innerHTML = both(\"The picture is larger than 500 KB (\" + kb + \" KB).\", \"Gambar lebih besar daripada 500 KB (\" + kb + \" KB).\"); return; }\n        var fd = new FormData();\n        fd.append(\"file\", file);\n        m.innerHTML = both(\"Uploading\u2026\", \"Memuat naik\u2026\");\n        fetch(\"/api/avatar\", { method: \"POST\", credentials: \"same-origin\", body: fd }).then(handle).then(function (d) { me.avatar_url = d.avatar_url; showMe(); signedIn(both(\"The picture is saved.\", \"Gambar disimpan.\")); })\n          .catch(function (err) { m.innerHTML = errText(err); });\n      });\n      var p = q(\"#bl-pw\");\n      if (p) p.addEventListener(\"submit\", function (e) {\n        e.preventDefault();\n        var m = msgOf(p); m.innerHTML = \"\";\n        if (p.new_password.value !== p.new_password2.value) { m.innerHTML = SAME; return; }\n        api(\"password\", { current: p.current.value, new_password: p.new_password.value }).then(function () { signedIn(both(\"The password is changed.\", \"Kata laluan sudah ditukar.\")); })\n          .catch(function (err) { m.innerHTML = errText(err); });\n      });\n      var k = q(\"#bl-key\");\n      if (k) k.addEventListener(\"submit\", function (e) {\n        e.preventDefault();\n        var m = msgOf(k); m.innerHTML = \"\";\n        api(\"recovery-key\", { password: k.password.value }).then(function (d) { showKey(me.username, d.recovery_key, false); }).catch(function (err) { m.innerHTML = errText(err); });\n      });\n      var del = q(\"#bl-delete\");\n      del.addEventListener(\"submit\", function (e) {\n        e.preventDefault();\n        var m = msgOf(del), b = del.querySelector(\"button[type=submit]\");\n        m.innerHTML = \"\";\n        if (!b.getAttribute(\"data-sure\")) { b.setAttribute(\"data-sure\", \"1\"); b.innerHTML = both(\"Delete it for good: press again\", \"Padam terus: tekan sekali lagi\"); return; }\n        api(\"account/delete\", { password: del.password.value, remove_comments: del.remove_comments.checked }).then(function () { me = null; showMe(); signedOut(\"login\", both(\"The account is deleted.\", \"Akaun sudah dipadam.\")); })\n          .catch(function (err) { m.innerHTML = errText(err); b.removeAttribute(\"data-sure\"); b.innerHTML = both(\"Delete my account\", \"Padam akaun saya\"); });\n      });\n    };\n    var start = function () {\n      var want = new URLSearchParams(location.search).get(\"mode\");\n      if (want !== \"register\" && want !== \"recover\") want = \"login\";\n      api(\"me\").then(function (d) { me = d.user; avatars = d.avatars; showMe(); if (me) signedIn(); else signedOut(want); }).catch(function () { signedOut(want); });\n    };\n    start();\n  }\n\n  if (!box && !acc && document.querySelector(\"[data-bl-account], [data-bl-acct]\")) api(\"me\").then(function (d) {\n    me = d.user; showMe();\n    var pr = document.querySelector(\"[data-profile]\");\n    if (pr && me && pr.getAttribute(\"data-profile\") === me.username) pr.querySelectorAll(\".bl-own-only\").forEach(function (x) { x.hidden = false; });\n  }).catch(function () {});\n  document.querySelectorAll(\"[data-set-lang]\").forEach(function (b) { b.addEventListener(\"click\", function () {\n    document.querySelectorAll(\"[data-placeholder-en]\").forEach(function (i) { i.placeholder = i.getAttribute(ms() ? \"data-placeholder-ms\" : \"data-placeholder-en\"); });\n  }); });\n})();\n";
const ADMIN_JS = "/* blog.choutes.com/admin: write posts, add pictures, look after the comments and the accounts (only the\n   maintainer, through Cloudflare Access). */\n(function () {\n  \"use strict\";\n  var app = document.getElementById(\"bl-admin\");\n  if (!app) return;\n  function esc(s) { return String(s == null ? \"\" : s).replace(/[&<>\"']/g, function (c) { return { \"&\": \"&amp;\", \"<\": \"&lt;\", \">\": \"&gt;\", '\"': \"&quot;\", \"'\": \"&#39;\" }[c]; }); }\n  function api(path, body, raw) {\n    var o = { credentials: \"same-origin\" };\n    if (body !== undefined) { o.method = \"POST\"; if (raw) o.body = body; else { o.headers = { \"content-type\": \"application/json\" }; o.body = JSON.stringify(body); } }\n    return fetch(\"/api/admin/\" + path, o).then(function (r) {\n      return r.json().catch(function () { return {}; }).then(function (d) { if (!r.ok) throw new Error(d.error || (\"HTTP \" + r.status)); return d; });\n    });\n  }\n  function day(sec) { return sec ? new Date(sec * 1000).toISOString().slice(0, 10) : \"\u2013\"; }\n  function stamp(sec) { return sec ? new Date(sec * 1000).toISOString().slice(0, 16).replace(\"T\", \" \") + \" UTC\" : \"\u2013\"; }\n  function ago(sec, t0) {\n    if (!sec) return \"never\";\n    var d = (t0 || Date.now() / 1000) - sec;\n    if (d < 120) return \"just now\";\n    if (d < 3600) return Math.floor(d / 60) + \" min ago\";\n    if (d < 86400) return Math.floor(d / 3600) + \" h ago\";\n    return Math.floor(d / 86400) + \" days ago\";\n  }\n  function av(u, size) {\n    var st = ' style=\"width:' + size + \"px;height:\" + size + 'px\"';\n    if (u.avatar_key) return '<span class=\"bl-av bl-av-own\"' + st + '><img src=\"/' + esc(u.avatar_key) + '\" alt=\"\"></span>';\n    var p = String(u.avatar || \"stand\").split(\"-\")[0], h = u.hue == null ? Math.round((u.id * 137.508) % 360) : u.hue;\n    if ([\"stand\", \"wave\", \"celebrate\", \"explorer\"].indexOf(p) < 0) p = \"stand\";\n    return '<span class=\"bl-av bl-av-h\" style=\"width:' + size + \"px;height:\" + size + \"px;--h:\" + h + '\"><img src=\"/assets/img/mascot-' + p + '.svg\" alt=\"\"></span>';\n  }\n  function cc(code) {\n    if (!/^[A-Z]{2}$/.test(code || \"\")) return '<span class=\"bl-muted\">\u2013</span>';\n    var name = code; try { name = new Intl.DisplayNames([\"en\"], { type: \"region\" }).of(code); } catch (e) {}\n    return '<span title=\"' + esc(name) + '\">' + String.fromCodePoint(0x1F1E6 + code.charCodeAt(0) - 65, 0x1F1E6 + code.charCodeAt(1) - 65) + \" \" + esc(name) + \"</span>\";\n  }\n  // Local date and time for the editor (datetime-local), and back to seconds.\n  function localInput(sec) { var d = new Date((sec || Date.now() / 1000) * 1000); d.setMinutes(d.getMinutes() - d.getTimezoneOffset()); return d.toISOString().slice(0, 16); }\n  var KINDS = {\n    register: \"Made the account\", login: \"Signed in\", login_failed: \"Wrong password\", logout: \"Signed out\", recover_failed: \"Wrong recovery key\",\n    password_recovered: \"New password with the recovery key\", password_set: \"Set a password\", password_changed: \"Changed the password\",\n    recovery_key_new: \"Made a new recovery key\", profile: \"Changed the profile\", picture: \"Uploaded a picture\", comment: \"Commented\",\n    comment_deleted: \"Deleted a comment\", react: \"Reacted\", rude: \"Rude text (blocked)\", blocked_by_admin: \"Blocked by you\",\n    unblocked_by_admin: \"Unblocked by you\", signed_out_by_admin: \"Signed out by you\", picture_removed_by_admin: \"Picture removed by you\",\n    name_reset_by_admin: \"Name reset by you\", report: \"Reported a comment\", login_locked: \"Tried to sign in while waiting\"\n  };\n  function kind(k) { return '<span class=\"bl-ev bl-ev-' + esc(k) + '\">' + esc(KINDS[k] || k) + \"</span>\"; }\n  var posts = [], openReports = 0;\n\n  function tabs(active) {\n    var t = function (k, label) { return '<button type=\"button\" data-tab=\"' + k + '\"' + (active === k ? ' class=\"on\"' : \"\") + \">\" + label + \"</button>\"; };\n    return '<div class=\"bl-tabs\">' + t(\"overview\", \"Overview\") + t(\"posts\", \"Posts\") + t(\"new\", \"New post\") + t(\"comments\", \"Comments\") + t(\"reports\", \"Reports\" + (openReports ? ' <span class=\"bl-badge\">' + openReports + \"</span>\" : \"\")) + t(\"users\", \"Accounts\") +\n      '<a class=\"bl-tab-link\" href=\"/\" target=\"_blank\" rel=\"noopener\">Open the blog \u2197</a></div>';\n  }\n  app.addEventListener(\"click\", function (e) {\n    var b = e.target.closest(\"[data-tab]\");\n    if (b) { var k = b.getAttribute(\"data-tab\"); if (k === \"overview\") showOverview(); else if (k === \"posts\") showPosts(); else if (k === \"new\") edit(null); else if (k === \"comments\") showComments(); else if (k === \"reports\") showReports(); else showUsers(\"\"); return; }\n    var u = e.target.closest(\"[data-user]\");\n    if (u) { e.preventDefault(); showUser(u.getAttribute(\"data-user\")); }\n  });\n  function fail(where) { return function (e) { app.innerHTML = tabs(where) + '<p class=\"bl-warn\">' + esc(e.message) + \"</p>\"; }; }\n  function userLink(id, name) { return id ? '<a href=\"#\" data-user=\"' + id + '\">@' + esc(name) + \"</a>\" : '<span class=\"bl-muted\">Deleted account</span>'; }\n\n  function showOverview() {\n    app.innerHTML = tabs(\"overview\") + '<p class=\"bl-muted\">Loading\u2026</p>';\n    api(\"overview\").then(function (d) {\n      var c = d.counts;\n      openReports = c.reports || 0;\n      var tile = function (n, label) { return '<div class=\"bl-stat\"><b>' + (n || 0) + \"</b><span>\" + label + \"</span></div>\"; };\n      app.innerHTML = tabs(\"overview\") + '<div class=\"bl-stats-grid\">' +\n        tile(c.users, \"accounts\") + tile(c.active_week, \"used this week\") + tile(c.new_week, \"new this week\") + tile(c.blocked, \"blocked now\") +\n        tile(c.posts, \"posts\") + tile(c.drafts, \"drafts\") + tile(c.comments, \"comments\") + tile(c.comments_day, \"comments today\") +\n        tile(c.reactions, \"likes and dislikes\") + tile(c.rude_week, \"rude texts this week\") + tile(c.reports, \"open reports\") + \"</div>\" +\n        '<p class=\"bl-muted small\">Accounts not used for 30 days are deleted every day by themselves (their comments stay). The activity is kept for 90 days. No IP address is kept.</p>' +\n        \"<h2>Latest activity</h2>\" + (d.recent.length ? '<div class=\"table-scroll\"><table class=\"req\"><thead><tr><th>When</th><th>Account</th><th>What</th><th>Details</th></tr></thead><tbody>' +\n        d.recent.map(function (e) { return \"<tr><td title=\\\"\" + stamp(e.at) + \"\\\">\" + ago(e.at, d.now) + \"</td><td>\" + userLink(e.user_id, e.username) + \"</td><td>\" + kind(e.kind) + \"</td><td class=\\\"bl-detail\\\">\" + esc(e.detail || \"\") + \"</td></tr>\"; }).join(\"\") +\n        \"</tbody></table></div>\" : '<p class=\"bl-muted\">Nothing yet.</p>');\n    }).catch(fail(\"overview\"));\n  }\n\n  function showPosts() {\n    app.innerHTML = tabs(\"posts\") + '<p class=\"bl-muted\">Loading\u2026</p>';\n    api(\"posts\").then(function (d) {\n      posts = d.posts;\n      app.innerHTML = tabs(\"posts\") + '<div class=\"table-scroll\"><table class=\"req\"><thead><tr><th>Date</th><th>Title</th><th>Address</th><th>State</th><th></th></tr></thead><tbody>' +\n        posts.map(function (p) {\n          return \"<tr><td>\" + day(p.created_at) + \"</td><td>\" + esc(p.title_en) + \"</td><td><a href=\\\"/p/\" + esc(p.slug) + '\" target=\"_blank\" rel=\"noopener\">/p/' + esc(p.slug) + \"</a></td><td>\" +\n            (p.published ? \"Published\" : \"<b>Draft</b>\") + '</td><td><button type=\"button\" class=\"btn btn-glass btn-small\" data-edit=\"' + p.id + '\">Edit</button></td></tr>';\n        }).join(\"\") + \"</tbody></table></div>\";\n      app.querySelectorAll(\"[data-edit]\").forEach(function (b) { b.addEventListener(\"click\", function () {\n        edit(posts.filter(function (p) { return String(p.id) === b.getAttribute(\"data-edit\"); })[0]);\n      }); });\n    }).catch(fail(\"posts\"));\n  }\n\n  function field(name, label, value, opts) {\n    opts = opts || {};\n    var input = opts.area ? '<textarea name=\"' + name + '\" rows=\"' + (opts.rows || 4) + '\"' + (opts.mono ? ' class=\"mono\"' : \"\") + \">\" + esc(value || \"\") + \"</textarea>\"\n      : '<input name=\"' + name + '\" value=\"' + esc(value || \"\") + '\"' + (opts.type ? ' type=\"' + opts.type + '\"' : \"\") + \">\";\n    return '<label class=\"bl-field' + (opts.wide ? \" wide\" : \"\") + '\"><span>' + label + \"</span>\" + input + (opts.help ? \"<small>\" + opts.help + \"</small>\" : \"\") + \"</label>\";\n  }\n  function edit(p) {\n    p = p || { published: 1, format: \"md\" };\n    var html = p.format === \"html\";\n    app.innerHTML = tabs(p.id ? \"\" : \"new\") + '<form class=\"bl-editor\">' +\n      '<h2>' + (p.id ? \"Edit: \" + esc(p.title_en) : \"New post\") + \"</h2>\" +\n      '<div class=\"bl-grid2\">' + field(\"title_en\", \"Title (English)\", p.title_en) + field(\"title_ms\", \"Title (Malay, optional)\", p.title_ms) +\n      field(\"summary_en\", \"Summary (English)\", p.summary_en, { help: \"One or two sentences for the list of posts.\" }) + field(\"summary_ms\", \"Summary (Malay, optional)\", p.summary_ms) +\n      field(\"slug\", \"Address (/p/\u2026)\", p.slug, { help: \"Made from the title when empty.\" }) + field(\"created_at\", \"Date and time\", p.id ? localInput(p.created_at) : \"\", { type: \"datetime-local\", help: p.id ? \"Your local time.\" : \"Empty: the moment you publish.\" }) + \"</div>\" +\n      field(\"cover\", \"Cover picture (optional)\", p.cover, { wide: true, help: \"Upload a picture below and press Use as cover, or paste an address.\" }) +\n      '<div class=\"bl-upload\"><input type=\"file\" accept=\"image/png,image/jpeg,image/webp,image/gif\" id=\"bl-file\"><button type=\"button\" class=\"btn btn-glass btn-small\" id=\"bl-up\">Upload picture</button>' +\n      '<span class=\"bl-muted\" id=\"bl-up-msg\"></span></div>' +\n      (html ? '<p class=\"bl-muted\">This post was imported from the old News page and is written in HTML.</p>' :\n        '<p class=\"bl-muted small\">Text: <code># Heading</code>, <code>**bold**</code>, <code>*italic*</code>, <code>- list</code>, <code>[link](https://\u2026)</code>, <code>![picture](/img/\u2026)</code>, <code>&gt; quote</code>, <code>```code```</code>.</p>') +\n      '<div class=\"bl-grid2\">' + field(\"body_en\", \"Text (English)\", p.body_en, { area: true, rows: 18, mono: true }) + field(\"body_ms\", \"Text (Malay, optional)\", p.body_ms, { area: true, rows: 18, mono: true }) + \"</div>\" +\n      '<label class=\"bl-check\"><input type=\"checkbox\" name=\"published\"' + (p.published ? \" checked\" : \"\") + \"> Published (unticked: a draft only you can see here)</label>\" +\n      '<div class=\"btn-row\"><button class=\"btn btn-light\" type=\"submit\">' + (p.id ? \"Save\" : \"Publish\") + '</button><button class=\"btn btn-glass\" type=\"button\" id=\"bl-prev\">Preview</button>' +\n      (p.id ? '<button class=\"btn btn-ghost bl-danger\" type=\"button\" id=\"bl-del\">Delete post</button>' : \"\") + '</div><p class=\"bl-msg\" aria-live=\"polite\"></p>' +\n      '<div class=\"bl-preview bl-body\" hidden></div></form>';\n    var f = app.querySelector(\"form\"), msg = f.querySelector(\".bl-msg\");\n    var lastUpload = \"\";\n    f.querySelector(\"#bl-up\").addEventListener(\"click\", function () {\n      var file = f.querySelector(\"#bl-file\").files[0], um = f.querySelector(\"#bl-up-msg\");\n      if (!file) { um.textContent = \"Choose a picture first.\"; return; }\n      var fd = new FormData(); fd.append(\"file\", file);\n      um.textContent = \"Uploading\u2026\";\n      api(\"upload\", fd, true).then(function (d) {\n        lastUpload = d.url;\n        um.innerHTML = 'Uploaded: <code>' + esc(d.url) + '</code> <button type=\"button\" class=\"linklike\" id=\"bl-ins\">Insert in the text</button> \u00b7 <button type=\"button\" class=\"linklike\" id=\"bl-cov\">Use as cover</button>';\n        um.querySelector(\"#bl-ins\").addEventListener(\"click\", function () {\n          var ta = f.body_en; var s = ta.selectionStart || ta.value.length;\n          ta.value = ta.value.slice(0, s) + (html ? '\\n<figure><img src=\"' + lastUpload + '\" alt=\"\"></figure>\\n' : \"\\n![](\" + lastUpload + \")\\n\") + ta.value.slice(s);\n        });\n        um.querySelector(\"#bl-cov\").addEventListener(\"click\", function () { f.cover.value = lastUpload; });\n      }).catch(function (e) { um.textContent = e.message; });\n    });\n    f.querySelector(\"#bl-prev\").addEventListener(\"click\", function () {\n      var pv = f.querySelector(\".bl-preview\");\n      api(\"preview\", { text: f.body_en.value, format: p.format }).then(function (d) { pv.innerHTML = d.html; pv.hidden = false; });\n    });\n    if (p.id) f.querySelector(\"#bl-del\").addEventListener(\"click\", function (e) {\n      var b = e.currentTarget;\n      if (!b.getAttribute(\"data-sure\")) { b.setAttribute(\"data-sure\", \"1\"); b.textContent = \"Delete it and its comments for good?\"; return; }\n      api(\"posts/\" + p.id + \"/delete\", {}).then(showPosts);\n    });\n    f.addEventListener(\"submit\", function (e) {\n      e.preventDefault();\n      msg.textContent = \"Saving\u2026\";\n      var data = { id: p.id, format: p.format };\n      [\"title_en\", \"title_ms\", \"summary_en\", \"summary_ms\", \"slug\", \"cover\", \"body_en\", \"body_ms\"].forEach(function (k) { data[k] = f[k].value; });\n      data.created_at = f.created_at.value ? Math.floor(new Date(f.created_at.value).getTime() / 1000) : (p.id ? p.created_at : 0);\n      data.published = f.published.checked;\n      api(\"posts\", data).then(function (d) { msg.innerHTML = 'Saved: <a href=\"/p/' + esc(d.slug) + '\" target=\"_blank\" rel=\"noopener\">/p/' + esc(d.slug) + \"</a>\"; p.id = d.id; p.slug = d.slug; })\n        .catch(function (err) { msg.textContent = err.message; });\n    });\n  }\n\n  function showComments() {\n    app.innerHTML = tabs(\"comments\") + '<p class=\"bl-muted\">Loading\u2026</p>';\n    api(\"comments\").then(function (d) {\n      app.innerHTML = tabs(\"comments\") + \"<h2>Latest comments</h2>\" + (d.comments.length ? '<div class=\"bl-mod\">' + d.comments.map(function (c) {\n        return '<div class=\"bl-mod-row' + (c.deleted ? \" gone\" : \"\") + (c.is_admin ? \" official\" : \"\") + '\"><div><strong>' + (c.is_admin ? \"Choutes Project (you)\" : c.user_id ? esc(c.display_name || c.username) : \"Deleted account\") + '</strong> <span class=\"bl-muted\">' +\n          (c.user_id ? userLink(c.user_id, c.username) + \" \u00b7 \" : \"\") + (c.parent_id ? \"reply \u00b7 \" : \"\") + (c.country ? cc(c.country) + \" \u00b7 \" : \"\") + (c.ip ? esc(c.ip) + \" \u00b7 \" : \"\") + stamp(c.created_at) +\n          ' \u00b7 <a href=\"/p/' + esc(c.slug) + \"#c\" + c.id + '\" target=\"_blank\" rel=\"noopener\">/p/' + esc(c.slug) + \"</a>\" + (c.deleted ? \" \u00b7 deleted\" : \"\") + \"</span><p>\" + esc(c.body) + \"</p>\" +\n          '<div class=\"bl-admin-reply\" hidden><textarea rows=\"3\" maxlength=\"2000\" placeholder=\"Reply as Choutes Project\"></textarea><div class=\"btn-row\"><button type=\"button\" class=\"btn btn-light btn-small\" data-send=\"' + c.id + '\">Send the reply</button></div><p class=\"bl-msg\"></p></div></div>' +\n          (c.deleted ? \"\" : '<div class=\"btn-row\"><button type=\"button\" class=\"btn btn-glass btn-small\" data-reply>Reply</button><button type=\"button\" class=\"btn btn-ghost btn-small\" data-del=\"' + c.id + '\">Delete</button></div>') + \"</div>\";\n      }).join(\"\") + \"</div>\" : '<p class=\"bl-muted\">No comments yet.</p>');\n      app.querySelectorAll(\"[data-reply]\").forEach(function (b) { b.addEventListener(\"click\", function () { var r = b.closest(\".bl-mod-row\").querySelector(\".bl-admin-reply\"); r.hidden = !r.hidden; if (!r.hidden) r.querySelector(\"textarea\").focus(); }); });\n      app.querySelectorAll(\"[data-send]\").forEach(function (b) { b.addEventListener(\"click\", function () {\n        var box = b.closest(\".bl-admin-reply\");\n        api(\"comments/\" + b.getAttribute(\"data-send\") + \"/reply\", { body: box.querySelector(\"textarea\").value }).then(showComments).catch(function (e) { box.querySelector(\".bl-msg\").textContent = e.message; });\n      }); });\n      app.querySelectorAll(\"[data-del]\").forEach(function (b) { b.addEventListener(\"click\", function () { api(\"comments/\" + b.getAttribute(\"data-del\") + \"/delete\", {}).then(showComments); }); });\n    }).catch(fail(\"comments\"));\n  }\n\n  var REASON = { spam: \"Spam or advertising\", rude: \"Rude, hateful, or harassing\", false: \"False or misleading\", offtopic: \"Not about the post\", other: \"Something else\" };\n  function showReports() {\n    app.innerHTML = tabs(\"reports\") + '<p class=\"bl-muted\">Loading\u2026</p>';\n    api(\"reports\").then(function (d) {\n      openReports = d.reports.filter(function (r) { return r.status === \"open\"; }).length;\n      app.innerHTML = tabs(\"reports\") + \"<h2>Reports</h2>\" + (d.reports.length ? '<div class=\"bl-mod\">' + d.reports.map(function (r) {\n        var open = r.status === \"open\";\n        return '<div class=\"bl-mod-row bl-report' + (open ? \"\" : \" gone\") + '\"><div><span class=\"bl-ev ' + (open ? \"bl-ev-rude\" : \"\") + '\">' + (open ? \"Open\" : r.status) + \"</span> \" +\n          \"<strong>\" + esc(REASON[r.reason] || r.reason) + \"</strong>\" + (r.times > 1 ? ' <span class=\"bl-muted\">(' + r.times + \" reports for this comment)</span>\" : \"\") +\n          '<p class=\"bl-muted\">' + stamp(r.at) + \" \u00b7 reported by \" + userLink(r.reporter_id, r.reporter) + (r.note ? \" \u00b7 \u201c\" + esc(r.note) + \"\u201d\" : \"\") + \"</p>\" +\n          '<blockquote class=\"bl-quote\">' + esc(r.body) + \"</blockquote>\" +\n          '<p class=\"bl-muted\">Written by ' + userLink(r.author_id, r.author) + \" \u00b7 \" + stamp(r.comment_at) + ' \u00b7 <a href=\"/p/' + esc(r.slug) + \"#c\" + r.comment_id + '\" target=\"_blank\" rel=\"noopener\">/p/' + esc(r.slug) + \"</a>\" + (r.deleted ? \" \u00b7 comment deleted\" : \"\") + \"</p></div>\" +\n          (open ? '<div class=\"bl-rep-btns\"><button type=\"button\" class=\"btn btn-danger btn-small\" data-rep=\"' + r.id + '\" data-act=\"remove\">Delete the comment</button>' +\n            '<button type=\"button\" class=\"btn btn-glass btn-small\" data-rep=\"' + r.id + '\" data-act=\"dismiss\">Keep it</button></div>' : \"\") + \"</div>\";\n      }).join(\"\") + \"</div>\" : '<p class=\"bl-muted\">No reports. </p>');\n      app.querySelectorAll(\"[data-rep]\").forEach(function (b) { b.addEventListener(\"click\", function () {\n        api(\"reports/\" + b.getAttribute(\"data-rep\") + \"/\" + b.getAttribute(\"data-act\"), {}).then(showReports);\n      }); });\n    }).catch(fail(\"reports\"));\n  }\n\n  function showUsers(q) {\n    app.innerHTML = tabs(\"users\") + '<p class=\"bl-muted\">Loading\u2026</p>';\n    api(\"users?q=\" + encodeURIComponent(q || \"\")).then(function (d) {\n      var t0 = d.now;\n      app.innerHTML = tabs(\"users\") + '<form class=\"bl-user-search\"><input type=\"search\" name=\"q\" value=\"' + esc(q || \"\") + '\" placeholder=\"Search a username or a name\"><button class=\"btn btn-glass btn-small\" type=\"submit\">Search</button>' +\n        '<span class=\"bl-muted\">' + d.users.length + \" account\" + (d.users.length === 1 ? \"\" : \"s\") + \"</span></form>\" +\n        (d.users.length ? '<div class=\"table-scroll\"><table class=\"req bl-users\"><thead><tr><th></th><th>Account</th><th>Country \u00b7 IP</th><th>Since</th><th>Last used</th><th>Deleted on</th><th>Comments</th><th>Rude</th><th>State</th></tr></thead><tbody>' +\n        d.users.map(function (u) {\n          var seen = u.last_seen || u.created_at;\n          return '<tr><td>' + av(u, 32) + '</td><td><a href=\"#\" data-user=\"' + u.id + '\"><strong>' + esc(u.display_name || u.username) + \"</strong></a><br><span class=\\\"bl-muted\\\">@\" + esc(u.username) + (u.has_password ? \"\" : \" \u00b7 no password yet\") + (u.email ? \"<br>\" + esc(u.email) : \"\") + \"</span></td><td>\" + cc(u.country) + '<br><span class=\"bl-muted\">' + esc(u.ip || \"\u2013\") + \"</span></td>\" +\n            \"<td>\" + day(u.created_at) + '</td><td title=\"' + stamp(seen) + '\">' + ago(seen, t0) + \"</td><td>\" + day(seen + 30 * 86400) + \"</td><td>\" + u.comments + \"</td><td>\" + u.strikes + \"</td><td>\" +\n            (u.blocked_until > t0 ? '<span class=\"bl-ev bl-ev-rude\">Blocked until ' + day(u.blocked_until) + \"</span>\" : \"Can comment\") + (u.sessions ? \" \u00b7 signed in\" : \"\") + \"</td></tr>\";\n        }).join(\"\") + \"</tbody></table></div>\" : '<p class=\"bl-muted\">No account.</p>');\n      app.querySelector(\".bl-user-search\").addEventListener(\"submit\", function (e) { e.preventDefault(); showUsers(e.target.q.value); });\n    }).catch(fail(\"users\"));\n  }\n\n  function showUser(id) {\n    app.innerHTML = tabs(\"users\") + '<p class=\"bl-muted\">Loading\u2026</p>';\n    api(\"users/\" + id).then(function (d) {\n      var u = d.user, t0 = d.now, seen = u.last_seen || u.created_at;\n      var row = function (k, v) { return \"<tr><th>\" + k + \"</th><td>\" + v + \"</td></tr>\"; };\n      var likes = d.reactions.filter(function (r) { return r.value === 1; }).length, dislikes = d.reactions.length - likes;\n      app.innerHTML = tabs(\"users\") + '<p><button type=\"button\" class=\"linklike\" data-tab=\"users\">\u2190 All accounts</button></p>' +\n        '<div class=\"bl-user-head\">' + av(u, 72) + \"<div><h2>\" + esc(u.display_name || u.username) + '</h2><span class=\"bl-muted\">@' + esc(u.username) + \" \u00b7 account \" + u.id + \"</span></div></div>\" +\n        '<div class=\"bl-user-grid\"><table class=\"req bl-kv\"><tbody>' +\n        row(\"Gender\", u.gender === \"male\" ? \"Male\" : u.gender === \"female\" ? \"Female\" : \"not said\") +\n        row(\"Bio\", u.bio ? esc(u.bio) : '<span class=\"bl-muted\">none</span>') +\n        row(\"Profile\", '<a href=\"/u/' + esc(u.username) + '\" target=\"_blank\" rel=\"noopener\">/u/' + esc(u.username) + \"</a>\") +\n        row(\"Country\", cc(u.country)) + row(\"IP address\", esc(u.ip || \"\u2013\")) + row(\"Made from\", cc(u.reg_country) + \" \u00b7 \" + esc(u.reg_ip || \"\u2013\")) + row(\"E-mail\", u.email ? esc(u.email) : \"\u2013\") +\n        row(\"Made\", stamp(u.created_at)) + row(\"Accepted the terms\", u.terms_at ? stamp(u.terms_at) + \" (Terms of Use, Privacy Policy, 13 or older)\" : \"before the checkboxes came (made before 29 November 2026)\") + row(\"Last used\", stamp(seen) + \" (\" + ago(seen, t0) + \")\") +\n        row(\"Deleted by itself on\", day(seen + 30 * 86400) + \" if not used again\") +\n        row(\"Password\", u.has_password ? \"set\" : \"not yet (signs in with the old token)\") +\n        row(\"Signed in on\", d.sessions + \" device\" + (d.sessions === 1 ? \"\" : \"s\")) +\n        row(\"Comments\", d.comments.filter(function (c) { return !c.deleted; }).length + \" (\" + d.comments.filter(function (c) { return c.deleted; }).length + \" deleted)\") +\n        row(\"Likes / dislikes given\", likes + \" / \" + dislikes) +\n        row(\"Rude texts\", u.strikes + (u.last_strike ? \" (last \" + day(u.last_strike) + \")\" : \"\")) +\n        row(\"Commenting\", u.blocked_until > t0 ? \"<b>blocked until \" + day(u.blocked_until) + \"</b>\" : \"allowed\") +\n        row(\"Wrong passwords\", (u.fails || 0) + (u.last_fail ? \" (last \" + stamp(u.last_fail) + \")\" : \"\")) +\n        \"</tbody></table>\" +\n        '<div class=\"bl-actions-box\"><h3>Actions</h3>' +\n        '<div class=\"btn-row\"><button type=\"button\" class=\"btn btn-glass btn-small\" data-act=\"block\" data-days=\"7\">Block comments 7 days</button>' +\n        '<button type=\"button\" class=\"btn btn-glass btn-small\" data-act=\"block\" data-days=\"365\">Block comments 1 year</button>' +\n        '<button type=\"button\" class=\"btn btn-glass btn-small\" data-act=\"block\" data-days=\"0\">Unblock</button></div>' +\n        '<div class=\"btn-row\"><button type=\"button\" class=\"btn btn-glass btn-small\" data-act=\"signout\">Sign out everywhere</button>' +\n        (u.avatar_key ? '<button type=\"button\" class=\"btn btn-glass btn-small\" data-act=\"picture\">Remove the picture</button>' : \"\") +\n        ((u.display_name && u.display_name !== u.username) || u.bio ? '<button type=\"button\" class=\"btn btn-glass btn-small\" data-act=\"rename\">Reset the name and bio</button>' : \"\") + \"</div>\" +\n        '<div class=\"btn-row\"><button type=\"button\" class=\"btn btn-danger btn-small\" data-act=\"delete\" data-comments=\"keep\">Delete the account, keep its comments</button>' +\n        '<button type=\"button\" class=\"btn btn-danger btn-small\" data-act=\"delete\" data-comments=\"delete\">Delete the account and its comments</button></div>' +\n        '<p class=\"bl-msg\" aria-live=\"polite\"></p></div></div>' +\n        \"<h2>Activity</h2>\" + (d.events.length ? '<div class=\"table-scroll\"><table class=\"req\"><thead><tr><th>When</th><th>What</th><th>Details</th></tr></thead><tbody>' +\n        d.events.map(function (e) { return \"<tr><td>\" + stamp(e.at) + \"</td><td>\" + kind(e.kind) + '</td><td class=\"bl-detail\">' + esc(e.detail || \"\") + \"</td></tr>\"; }).join(\"\") +\n        \"</tbody></table></div>\" : '<p class=\"bl-muted\">No activity in the last 90 days.</p>') +\n        \"<h2>Comments</h2>\" + (d.comments.length ? '<div class=\"bl-mod\">' + d.comments.map(function (c) {\n          return '<div class=\"bl-mod-row' + (c.deleted ? \" gone\" : \"\") + '\"><div><span class=\"bl-muted\">' + stamp(c.created_at) + ' \u00b7 <a href=\"/p/' + esc(c.slug) + \"#c\" + c.id + '\" target=\"_blank\" rel=\"noopener\">/p/' + esc(c.slug) + \"</a>\" +\n            (c.deleted ? \" \u00b7 deleted\" : \"\") + \"</span><p>\" + esc(c.body) + \"</p></div>\" + (c.deleted ? \"\" : '<button type=\"button\" class=\"btn btn-ghost btn-small\" data-cdel=\"' + c.id + '\">Delete</button>') + \"</div>\";\n        }).join(\"\") + \"</div>\" : '<p class=\"bl-muted\">No comments.</p>');\n      var msg = app.querySelector(\".bl-actions-box .bl-msg\");\n      app.querySelectorAll(\"[data-act]\").forEach(function (b) { b.addEventListener(\"click\", function () {\n        var act = b.getAttribute(\"data-act\");\n        if (act === \"delete\" && !b.getAttribute(\"data-sure\")) { b.setAttribute(\"data-sure\", \"1\"); b.textContent = \"Press again to delete @\" + u.username + \" for good\"; return; }\n        msg.textContent = \"\u2026\";\n        api(\"users/\" + u.id + \"/\" + act, { days: parseInt(b.getAttribute(\"data-days\") || \"0\", 10), comments: b.getAttribute(\"data-comments\") }).then(function () {\n          if (act === \"delete\") showUsers(\"\"); else showUser(u.id);\n        }).catch(function (e) { msg.textContent = e.message; });\n      }); });\n      app.querySelectorAll(\"[data-cdel]\").forEach(function (b) { b.addEventListener(\"click\", function () { api(\"comments/\" + b.getAttribute(\"data-cdel\") + \"/delete\", {}).then(function () { showUser(u.id); }); }); });\n    }).catch(fail(\"users\"));\n  }\n\n  showOverview();\n})();\n";
const BLOG_CSS = "/* blog.choutes.com: a news page, on top of the styles of choutes.com */\n\n/* ---- the masthead ---- */\n.bl-mast { padding: clamp(18px, 3vw, 30px) 0 0; }\n.bl-mast-top { display: flex; justify-content: space-between; gap: 12px; flex-wrap: wrap; padding-bottom: 10px; border-bottom: 1px solid var(--line); color: var(--muted); font-size: .84rem; }\n.bl-mast-links { display: flex; gap: 16px; }\n.bl-mast-links a { color: var(--muted); text-decoration: none; font-weight: 600; }\n.bl-mast-links a:hover { color: var(--text); }\n.bl-mast-title { display: block; text-align: center; padding: clamp(14px, 2.4vw, 24px) 0 clamp(10px, 1.6vw, 16px); color: var(--text); text-decoration: none;\n  font: 700 clamp(2rem, 6vw, 3.8rem)/1 var(--font-display); letter-spacing: -.035em; }\n.bl-mast-title span { font-weight: 500; color: var(--muted); }\n.bl-mast-title b { font-weight: 700; color: var(--text); }\n.bl-mast-bar { display: flex; justify-content: space-between; align-items: center; gap: 14px; flex-wrap: wrap; padding: 10px 0; border-top: 3px double var(--line-strong); border-bottom: 1px solid var(--line-strong); }\n.bl-mast-sub { color: var(--muted); font-size: .88rem; text-transform: uppercase; letter-spacing: .1em; font-weight: 600; }\n.bl-mast.small .bl-mast-title { font-size: clamp(1.5rem, 3.6vw, 2.2rem); padding: 12px 0 10px; }\n.bl-search { display: flex; gap: 8px; min-width: min(100%, 320px); }\n.bl-search input { flex: 1; min-width: 0; height: 36px; padding: 0 12px; border-radius: 10px; border: 1px solid var(--line-strong); background: var(--bg); color: var(--text); font: 500 .92rem var(--font-text); }\n\n/* ---- the front page ---- */\n.bl-section { padding-top: clamp(22px, 3vw, 34px); }\n.bl-section-title { display: flex; align-items: center; gap: 12px; margin: clamp(28px, 4vw, 44px) 0 16px; font: 700 .8rem/1 var(--font-text); letter-spacing: .14em; text-transform: uppercase; color: var(--text); }\n.bl-section-title::after { content: \"\"; flex: 1; height: 1px; background: var(--line-strong); }\n.bl-kicker { display: block; color: var(--accent-text); font: 700 .76rem/1.3 var(--font-text); letter-spacing: .1em; text-transform: uppercase; }\n.bl-stats { color: var(--muted); font-size: .84rem; white-space: nowrap; }\n.bl-lead { display: grid; grid-template-columns: minmax(0, 1.45fr) minmax(0, 1fr); gap: clamp(18px, 3vw, 36px); align-items: center; padding-bottom: clamp(20px, 3vw, 30px); border-bottom: 1px solid var(--line); }\n.bl-lead:not(:has(.bl-lead-img)) { grid-template-columns: 1fr; }\n.bl-lead-img img, .bl-tile-img img, .bl-row-img img { display: block; width: 100%; height: auto; aspect-ratio: 16 / 9; object-fit: cover; border-radius: var(--radius-m); border: 1px solid var(--line); background: var(--surface); }\n.bl-lead h2 { font: 700 clamp(1.6rem, 3.4vw, 2.5rem)/1.12 var(--font-display); letter-spacing: -.025em; margin: 10px 0 12px; }\n.bl-lead h2 a, .bl-tile h3 a, .bl-row h3 a { color: var(--text); text-decoration: none; }\n.bl-lead h2 a:hover, .bl-tile h3 a:hover, .bl-row h3 a:hover { color: var(--accent-text); }\n.bl-lead p { color: var(--muted); font-size: 1.05rem; line-height: 1.6; margin: 0 0 16px; }\n.bl-meta { display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; font-size: .92rem; }\n.bl-more { font-weight: 600; text-decoration: none; }\n.bl-tiles { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: clamp(16px, 2.4vw, 28px); }\n.bl-tile { display: grid; gap: 8px; align-content: start; min-width: 0; }\n.bl-tile + .bl-tile { border-left: 1px solid var(--line); padding-left: clamp(16px, 2.4vw, 28px); }\n.bl-tile-img { margin-bottom: 4px; }\n.bl-tile h3 { font: 600 1.14rem/1.3 var(--font-display); margin: 0; }\n.bl-tile p { color: var(--muted); font-size: .93rem; margin: 0; display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }\n.bl-columns { display: grid; grid-template-columns: minmax(0, 1fr) 300px; gap: clamp(24px, 4vw, 48px); align-items: start; }\n.bl-columns > div:empty { display: none; }\n.bl-columns:has(> div:empty) { grid-template-columns: 1fr; margin-top: 24px; }\n.bl-columns:has(> div:empty) .bl-side { grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); position: static; }\n.bl-rows { display: grid; }\n.bl-row { display: grid; grid-template-columns: 130px minmax(0, 1fr) 150px; gap: 18px; align-items: start; padding: 16px 0; border-top: 1px solid var(--line); }\n.bl-row:first-child { border-top: 0; padding-top: 0; }\n.bl-row:not(:has(.bl-row-img)) { grid-template-columns: 130px minmax(0, 1fr); }\n.bl-row .bl-kicker { color: var(--muted); padding-top: 4px; }\n.bl-row h3 { font: 600 1.08rem/1.3 var(--font-display); margin: 0 0 6px; }\n.bl-row p { color: var(--muted); font-size: .92rem; margin: 0; }\n.bl-pager { display: flex; justify-content: space-between; margin-top: 28px; padding-top: 18px; border-top: 1px solid var(--line); }\n.bl-empty, .bl-muted { color: var(--muted); }\n.bl-muted.small, .bl-panel .small { font-size: .85rem; margin: 0; }\n\n/* ---- the side column ---- */\n.bl-side { display: grid; gap: 14px; position: sticky; top: calc(var(--head-h) + 20px); }\n.bl-box { border: 1px solid var(--line); border-radius: var(--radius-m); background: var(--surface); padding: 18px 20px; }\n.bl-box h2 { font: 700 .76rem/1 var(--font-text); letter-spacing: .12em; text-transform: uppercase; color: var(--muted); margin: 0 0 10px; }\n.bl-box p { color: var(--muted); font-size: .92rem; margin: 0 0 12px; }\n.bl-links { display: flex; gap: 8px; flex-wrap: wrap; }\n\n/* ---- a story ---- */\n.bl-post-section { padding-top: clamp(18px, 2.6vw, 28px); }\n.bl-main { min-width: 0; }\n.bl-post-head { padding-bottom: 18px; margin-bottom: 22px; border-bottom: 1px solid var(--line); }\n.bl-post h1 { font: 700 clamp(1.9rem, 4.4vw, 2.9rem)/1.1 var(--font-display); letter-spacing: -.03em; margin: 10px 0 14px; }\n.bl-standfirst { font-size: clamp(1.08rem, 1.8vw, 1.25rem); line-height: 1.55; color: var(--muted); margin: 0 0 16px; max-width: 40em; }\n.bl-byline { display: flex; align-items: center; gap: 10px; font-weight: 600; font-size: .92rem; }\n.bl-byline img { border-radius: 8px; }\n.bl-share { margin-left: auto; height: 32px; padding: 0 12px; border-radius: 999px; border: 1px solid var(--line-strong); background: transparent; color: var(--muted); font: 600 .84rem var(--font-text); cursor: pointer; }\n.bl-share:hover { color: var(--text); border-color: var(--accent); }\n.bl-hero { margin: 0 0 24px; }\n.bl-hero img, .bl-body img { width: 100%; height: auto; border-radius: 12px; border: 1px solid var(--line); }\n.bl-body { font-size: 1.05rem; line-height: 1.75; overflow-wrap: anywhere; max-width: 46em; }\n.bl-body > p:first-child::first-letter { float: left; font: 700 3.3em/.85 var(--font-display); margin: .06em .1em 0 0; color: var(--accent-text); }\n.bl-body h2 { font-size: 1.5rem; margin: 32px 0 10px; }\n.bl-body h3 { font-size: 1.18rem; margin: 24px 0 8px; }\n.bl-body figure { margin: 20px 0; }\n.bl-body figcaption { color: var(--muted); font-size: .88rem; margin-top: 6px; }\n.bl-body pre { overflow-x: auto; }\n.bl-body blockquote { margin: 18px 0; padding: 8px 18px; border-left: 3px solid var(--accent); background: var(--tint); border-radius: 0 10px 10px 0; }\n.bl-body .news-pair { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin: 16px 0; }\n.bl-body .news-shot img { width: 100%; height: auto; }\n.bl-body .news-sum { padding: 12px 16px; border-radius: 12px; background: var(--tint); overflow-wrap: anywhere; }\n.bl-prevnext { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin: 26px 0 6px; }\n.bl-prevnext a { display: grid; gap: 4px; padding: 14px 16px; border: 1px solid var(--line); border-radius: var(--radius-m); background: var(--surface); color: var(--text); text-decoration: none; font-weight: 600; }\n.bl-prevnext a:hover { border-color: var(--accent); }\n.bl-prevnext a.next { text-align: right; }\n.bl-prevnext small { color: var(--muted); font-weight: 600; font-size: .8rem; text-transform: uppercase; letter-spacing: .08em; }\n\n/* ---- likes and comments ---- */\n.bl-react { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; margin: 30px 0 8px; padding: 14px 0; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }\n.bl-rx-label { color: var(--muted); font-size: .92rem; }\n.bl-rx { display: inline-flex; gap: 6px; }\n.bl-rx-btn { display: inline-flex; align-items: center; gap: 6px; height: 32px; padding: 0 10px; border-radius: 999px; border: 1px solid var(--line-strong); background: transparent; color: var(--muted); font: 600 .85rem var(--font-text); cursor: pointer; }\n.bl-rx-btn svg { width: 16px; height: 16px; }\n.bl-rx-btn:hover { border-color: var(--accent); color: var(--text); }\n.bl-rx-btn.on { background: var(--accent); border-color: var(--accent); color: var(--on-accent); }\n.bl-comments { margin-top: 30px; }\n.bl-comments h2 { display: flex; align-items: center; gap: 10px; font-size: 1.4rem; margin: 0 0 14px; }\n.bl-count-badge { display: inline-grid; place-items: center; min-width: 28px; height: 24px; padding: 0 8px; border-radius: 999px; background: var(--tint-strong); color: var(--text); font: 700 .8rem var(--font-text); }\n.bl-note { padding: 12px 16px; border-radius: 12px; background: var(--tint); }\n.bl-warn { color: var(--bad); font-weight: 600; }\n.bl-ok { color: var(--ok); font-weight: 600; margin: 0; }\n.bl-c-new { display: grid; grid-template-columns: 40px 1fr; gap: 12px; margin-bottom: 18px; }\n.bl-c-new textarea { width: 100%; min-height: 84px; padding: 10px 12px; border-radius: 12px; border: 1px solid var(--line-strong); background: var(--bg); color: var(--text); font: 500 .95rem/1.5 var(--font-text); resize: vertical; }\n.bl-c-actions { display: flex; justify-content: space-between; align-items: center; margin-top: 8px; }\n.bl-c { display: grid; grid-template-columns: 40px minmax(0, 1fr); gap: 12px; padding: 14px 0; border-top: 1px solid var(--line); }\n.bl-c header { font-size: .92rem; }\n.bl-c-gone header strong { color: var(--muted); font-style: italic; font-weight: 600; }\n.bl-c-text { margin: 4px 0 8px; overflow-wrap: anywhere; }\n.bl-c footer { display: flex; align-items: center; gap: 14px; }\n.bl-c .bl-rx-btn { height: 28px; padding: 0 8px; font-size: .8rem; }\n.bl-av { display: inline-grid; place-items: end center; border-radius: 50%; overflow: hidden; flex: none; }\n.bl-av img { width: 86%; height: auto; margin-bottom: -4%; }\n.bl-av-own { place-items: stretch; background: var(--surface); }\n.bl-av-own img { width: 100%; height: 100%; object-fit: cover; }\n.bl-av-gone { background: var(--tint-strong); }\n.bl-av-violet { background: #7C5CFF; } .bl-av-blue { background: #3E7BFA; } .bl-av-teal { background: #13A8A0; }\n.bl-av-green { background: #3BA55C; } .bl-av-orange { background: #F08A24; } .bl-av-pink { background: #E0529C; }\n\n/* ---- the account page ---- */\n.wrap.narrow { max-width: 760px; }\n#bl-account { display: grid; grid-template-columns: minmax(0, 1fr); gap: 16px; }\n.bl-msg { min-height: 1.2em; margin: 2px 0 0; font-size: .92rem; }\n.bl-panel { display: grid; gap: 12px; align-content: start; border: 1px solid var(--line); border-radius: var(--radius-l); background: var(--surface); padding: 22px 24px; }\n.bl-panel h2 { font-size: 1.2rem; margin: 0; }\n.bl-panel label, .bl-field { display: grid; gap: 6px; font-size: .88rem; font-weight: 600; color: var(--muted); }\n.bl-panel input:not([type=checkbox]):not([type=radio]):not([type=file]), .bl-field input, .bl-field textarea, .bl-user-search input {\n  height: 42px; padding: 0 12px; border-radius: 10px; border: 1px solid var(--line-strong); background: var(--bg); color: var(--text); font: 500 .95rem var(--font-text); }\n.bl-panel .btn { justify-self: start; }\n.bl-panel, .bl-panel label, .bl-panel fieldset { min-width: 0; }\n.bl-panel input:not([type=checkbox]):not([type=radio]):not([type=file]) { width: 100%; min-width: 0; box-sizing: border-box; }\n.bl-panel .btn { max-width: 100%; white-space: normal; height: auto; min-height: 44px; text-align: center; }\n.bl-urgent { border-color: var(--accent); }\n.bl-danger-panel { border-color: color-mix(in srgb, var(--bad) 45%, var(--line)); }\n.btn-danger { background: var(--bad); color: #fff; border: 0; }\n.btn-danger:hover { filter: brightness(1.08); }\n.bl-field textarea { height: auto; padding: 10px 12px; line-height: 1.5; }\n.bl-field textarea.mono { font: .88rem/1.5 var(--font-mono); }\n.bl-field small { font-weight: 400; }\n.bl-field.wide { margin-top: 12px; }\n.bl-check { display: flex !important; align-items: center; gap: 8px; color: var(--text) !important; font-weight: 500 !important; }\n.bl-agree { display: grid; gap: 10px; margin: 16px 0 4px; padding: 14px 16px; border: 1px solid var(--line); border-radius: 12px; background: var(--surface-2); }\n.bl-check.bl-check-top { align-items: flex-start; font-weight: 400 !important; font-size: .92rem; line-height: 1.45; }\n.bl-check-top input { margin-top: 1px; }\n.bl-check-top a { color: var(--accent-text); font-weight: 600; }\n.bl-tok code { font-size: 1.05rem; letter-spacing: .04em; overflow-wrap: anywhere; }\n.bl-me { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; }\n.bl-me strong { display: block; font-size: 1.15rem; }\n.bl-me-actions { display: flex; gap: 8px; margin-left: auto; flex-wrap: wrap; }\n.bl-av-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(56px, 1fr)); gap: 8px; }\n.bl-av-opt { position: relative; display: grid !important; place-items: center; padding: 4px; border-radius: 12px; border: 2px solid transparent; cursor: pointer; }\n.bl-av-opt input { position: absolute; opacity: 0; pointer-events: none; }\n.bl-av-opt:has(input:checked) { border-color: var(--accent); }\n.bl-av-opt:has(input:focus-visible) { outline: 2px solid var(--accent); }\n.bl-panel fieldset { border: 0; padding: 0; margin: 0; display: grid; gap: 10px; }\n.bl-panel legend { font-size: .88rem; font-weight: 600; color: var(--muted); margin-bottom: 6px; }\n.bl-danger { color: var(--bad) !important; }\n.bl-rules { margin-top: 28px; color: var(--muted); }\n.bl-rules h2 { font-size: 1.1rem; color: var(--text); }\n.bl-tabs { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 4px; align-items: center; }\n.bl-tabs button { height: 38px; padding: 0 14px; border-radius: 10px; border: 1px solid var(--line-strong); background: transparent; color: var(--text); font: 600 .9rem var(--font-text); cursor: pointer; }\n.bl-tabs button.on { background: var(--accent); border-color: var(--accent); color: var(--on-accent); }\n.bl-tab-link { margin-left: auto; font-weight: 600; }\n\n/* ---- admin ---- */\n#bl-admin .bl-tabs { margin-bottom: 20px; }\n#bl-admin h2 { font-size: 1.25rem; margin: 26px 0 12px; }\n.bl-editor { display: grid; gap: 14px; }\n.bl-grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }\n.bl-upload { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; }\n.bl-preview { border: 1px dashed var(--line-strong); border-radius: 12px; padding: 16px 20px; }\n.bl-mod { display: grid; gap: 8px; margin-bottom: 28px; }\n.bl-mod-row { display: flex; justify-content: space-between; gap: 14px; padding: 12px 14px; border: 1px solid var(--line); border-radius: 12px; background: var(--surface); }\n.bl-mod-row p { margin: 6px 0 0; overflow-wrap: anywhere; }\n.bl-mod-row.gone { opacity: .5; }\n.bl-stats-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 10px; margin-bottom: 12px; }\n.bl-stat { display: grid; gap: 4px; padding: 14px 16px; border: 1px solid var(--line); border-radius: var(--radius-m); background: var(--surface); }\n.bl-stat b { font: 700 1.6rem/1 var(--font-display); }\n.bl-stat span { color: var(--muted); font-size: .85rem; }\n.bl-ev { display: inline-block; padding: 2px 8px; border-radius: 999px; background: var(--tint); font-size: .8rem; font-weight: 600; white-space: nowrap; }\n.bl-ev-rude, .bl-ev-login_failed, .bl-ev-recover_failed, .bl-ev-blocked_by_admin { background: color-mix(in srgb, var(--bad) 18%, transparent); color: var(--bad); }\n.bl-detail { max-width: 36em; overflow-wrap: anywhere; color: var(--muted); font-size: .9rem; }\n.bl-user-search { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; margin-bottom: 14px; }\n.bl-user-search input { flex: 1; min-width: 200px; max-width: 360px; }\n.bl-users td { vertical-align: middle; }\n.bl-user-head { display: flex; gap: 16px; align-items: center; margin-bottom: 16px; }\n.bl-user-head h2 { margin: 0 !important; }\n.bl-user-grid { display: grid; grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr); gap: 20px; align-items: start; }\n.bl-kv th { text-align: left; white-space: nowrap; color: var(--muted); font-weight: 600; }\n.bl-actions-box { display: grid; gap: 10px; padding: 18px 20px; border: 1px solid var(--line); border-radius: var(--radius-m); background: var(--surface); }\n.bl-actions-box h3 { margin: 0; font-size: 1rem; }\n.bl-actions-box .btn-row { gap: 8px; margin: 0; }\n\n@media (max-width: 980px) {\n  .bl-columns { grid-template-columns: 1fr; }\n  .bl-side { position: static; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); }\n  .bl-user-grid { grid-template-columns: 1fr; }\n}\n@media (max-width: 760px) {\n  .bl-lead { grid-template-columns: 1fr; }\n  .bl-tiles { grid-template-columns: 1fr; }\n  .bl-tile + .bl-tile { border-left: 0; padding-left: 0; border-top: 1px solid var(--line); padding-top: 18px; }\n  .bl-row, .bl-row:not(:has(.bl-row-img)) { grid-template-columns: minmax(0, 1fr) 96px; }\n  .bl-row:not(:has(.bl-row-img)) { grid-template-columns: 1fr; }\n  .bl-row .bl-kicker { grid-column: 1 / -1; padding: 0; }\n  .bl-grid2, .bl-body .news-pair, .bl-prevnext { grid-template-columns: 1fr; }\n  .bl-prevnext a.next { text-align: left; }\n  .bl-mast-top { justify-content: center; }\n  .bl-mast-bar { justify-content: center; }\n  .bl-mast-sub { text-align: center; }\n  .bl-search { width: 100%; }\n}\n\n/* ---- the account page: sign in, create, recover ---- */\n.bl-auth-section { padding-bottom: clamp(48px, 7vw, 96px); }\n.bl-auth { display: grid; grid-template-columns: minmax(0, 460px) minmax(0, 1fr); gap: clamp(28px, 5vw, 64px); align-items: start; max-width: 1080px; margin: 0 auto; }\n.bl-auth.signed { grid-template-columns: minmax(0, 1fr) minmax(0, 320px); }\n.bl-auth.signed .bl-auth-side h2, .bl-auth.signed .bl-auth-side > p, .bl-auth.signed .bl-auth-side > .bl-feats:first-of-type { display: none; }\n.bl-card { display: grid; gap: 18px; padding: clamp(22px, 3.4vw, 34px); border: 1px solid var(--line); border-radius: var(--radius-l); background: var(--surface); box-shadow: var(--shadow); }\n.bl-loading { grid-auto-flow: column; justify-content: start; align-items: center; gap: 12px; color: var(--muted); }\n.bl-spinner { width: 20px; height: 20px; border-radius: 50%; border: 2px solid var(--line-strong); border-top-color: var(--accent); animation: bl-spin .8s linear infinite; }\n@keyframes bl-spin { to { transform: rotate(360deg); } }\n.bl-seg { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 4px; padding: 4px; border-radius: 12px; background: var(--tint); border: 1px solid var(--line); }\n.bl-seg button { min-height: 38px; padding: 6px 8px; border: 0; border-radius: 9px; background: transparent; color: var(--muted); font: 600 .86rem/1.2 var(--font-text); cursor: pointer; transition: background .15s, color .15s; }\n.bl-seg button:hover { color: var(--text); }\n.bl-seg button.on { background: var(--surface); color: var(--text); box-shadow: 0 1px 3px rgba(0, 0, 0, .18); }\n.bl-card-head { display: grid; gap: 6px; }\n.bl-card-head h1 { font: 700 clamp(1.5rem, 3vw, 1.85rem)/1.15 var(--font-display); letter-spacing: -.02em; margin: 0; }\n.bl-card-head p { color: var(--muted); margin: 0; }\n.bl-auth-card form { display: grid; gap: 16px; }\n.bl-fld { display: grid; gap: 7px; min-width: 0; }\n.bl-lbl { font-size: .86rem; font-weight: 600; color: var(--text); }\n.bl-fld input, .bl-keybox code { width: 100%; min-width: 0; box-sizing: border-box; height: 46px; padding: 0 14px; border-radius: 11px; border: 1px solid var(--line-strong); background: var(--bg); color: var(--text); font: 500 1rem var(--font-text); transition: border-color .15s, box-shadow .15s; }\n.bl-fld input:focus { outline: none; border-color: var(--accent); box-shadow: 0 0 0 3px color-mix(in srgb, var(--accent) 25%, transparent); }\n.bl-fld input::placeholder { color: var(--muted); opacity: .7; }\n.bl-pw { position: relative; display: block; }\n.bl-pw input { padding-right: 48px; }\n.bl-eye { position: absolute; right: 6px; top: 50%; transform: translateY(-50%); width: 36px; height: 36px; display: grid; place-items: center; border: 0; border-radius: 8px; background: transparent; color: var(--muted); cursor: pointer; }\n.bl-eye:hover, .bl-eye.on { color: var(--text); background: var(--tint); }\n.bl-eye svg, .bl-ico svg { width: 20px; height: 20px; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }\n.bl-hint { display: block; color: var(--muted); font-size: .82rem; line-height: 1.45; font-weight: 400; margin: 0; }\n.bl-meter { display: grid; grid-template-columns: repeat(4, 1fr); gap: 4px; }\n.bl-meter i { height: 4px; border-radius: 2px; background: var(--line-strong); transition: background .2s; }\n.bl-meter[data-s=\"1\"] i:nth-child(-n+1) { background: var(--bad); }\n.bl-meter[data-s=\"2\"] i:nth-child(-n+2) { background: #F0A030; }\n.bl-meter[data-s=\"3\"] i:nth-child(-n+3) { background: #7FB24A; }\n.bl-meter[data-s=\"4\"] i { background: var(--ok); }\n.bl-block { width: 100%; justify-content: center; min-height: 46px; }\n.btn.is-busy { opacity: .7; cursor: progress; }\n.bl-msg:empty { display: none; }\n.bl-auth-card .bl-msg, .bl-alert { margin: 0; padding: 11px 14px; border-radius: 10px; font-size: .9rem; line-height: 1.45; }\n.bl-auth-card .bl-msg { background: color-mix(in srgb, var(--bad) 13%, transparent); color: var(--bad); border: 1px solid color-mix(in srgb, var(--bad) 30%, transparent); }\n.bl-alert.bl-ok { background: color-mix(in srgb, var(--ok) 13%, transparent); border: 1px solid color-mix(in srgb, var(--ok) 30%, transparent); }\n.bl-alert-warn { background: color-mix(in srgb, #F0A030 13%, transparent); border: 1px solid color-mix(in srgb, #F0A030 35%, transparent); color: var(--text); }\n.bl-card-foot { display: grid; gap: 6px; padding-top: 16px; border-top: 1px solid var(--line); color: var(--muted); font-size: .92rem; }\n.bl-card-foot p { margin: 0; }\n.bl-card-foot .linklike { font-weight: 600; color: var(--accent-text); }\n.bl-ts:empty { display: none; }\n.bl-ts iframe { max-width: 100%; }\n.bl-keybox { display: flex; gap: 8px; align-items: center; }\n.bl-keybox code { display: flex; align-items: center; height: auto; min-height: 48px; padding: 10px 14px; font: 600 1rem/1.4 var(--font-mono); letter-spacing: .03em; overflow-wrap: anywhere; }\n.bl-ico { display: inline-grid; place-items: center; flex: none; width: 38px; height: 38px; border-radius: 11px; background: var(--tint); color: var(--accent-text); }\n.bl-ico.big { width: 52px; height: 52px; border-radius: 14px; }\n.bl-ico.big svg { width: 26px; height: 26px; }\n.bl-ico.ok { background: color-mix(in srgb, var(--ok) 16%, transparent); color: var(--ok); }\n.bl-auth-side { display: grid; gap: 14px; align-content: start; padding-top: 6px; }\n.bl-auth-side h2 { font: 700 clamp(1.35rem, 2.6vw, 1.7rem)/1.2 var(--font-display); letter-spacing: -.02em; margin: 0; }\n.bl-auth-side h3 { font: 700 .78rem/1 var(--font-text); letter-spacing: .12em; text-transform: uppercase; color: var(--muted); margin: 14px 0 0; }\n.bl-auth-side > p { margin: 0; }\n.bl-feats { list-style: none; margin: 0; padding: 0; display: grid; gap: 16px; }\n.bl-feats li { display: grid; grid-template-columns: 38px minmax(0, 1fr); gap: 14px; align-items: start; }\n.bl-feats strong { display: block; font-weight: 600; margin-bottom: 2px; }\n.bl-feats span:not(.bl-ico) { color: var(--muted); font-size: .93rem; line-height: 1.5; }\n.bl-feats.small { gap: 12px; }\n.bl-feats.small li { grid-template-columns: 32px minmax(0, 1fr); gap: 12px; }\n.bl-feats.small .bl-ico { width: 32px; height: 32px; border-radius: 9px; }\n.bl-feats.small .bl-ico svg { width: 17px; height: 17px; }\n.bl-feats.small strong { font-size: .93rem; }\n.bl-feats.small span:not(.bl-ico) { font-size: .88rem; }\n#bl-account > .bl-panel + .bl-panel, #bl-account > div + form, #bl-account > form + form { margin-top: 0; }\n\n/* ---- the feed page ---- */\n.bl-feed-head { display: grid; grid-template-columns: 52px minmax(0, 1fr); gap: 18px; align-items: start; }\n.bl-feed-head h1 { font: 700 clamp(1.7rem, 3.6vw, 2.4rem)/1.1 var(--font-display); letter-spacing: -.03em; margin: 2px 0 10px; }\n.bl-feed-head p { margin: 0; max-width: 40em; }\n.bl-feed-url { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-top: 22px; padding: 14px; border: 1px solid var(--line); border-radius: var(--radius-m); background: var(--surface); }\n.bl-feed-url code { flex: 1 1 240px; min-width: 0; padding: 8px 12px; border-radius: 8px; background: var(--bg); border: 1px solid var(--line); font: 600 .95rem var(--font-mono); overflow-wrap: anywhere; }\n\n@media (max-width: 900px) {\n  .bl-auth, .bl-auth.signed { grid-template-columns: minmax(0, 1fr); max-width: 560px; }\n}\n@media (max-width: 420px) {\n  .bl-seg button { font-size: .8rem; padding: 6px 4px; }\n  .bl-keybox { flex-direction: column; align-items: stretch; }\n  .bl-feed-head { grid-template-columns: 1fr; gap: 12px; }\n}\n\n/* ---- the review box ---- */\n.bl-box-review { border-color: color-mix(in srgb, var(--accent) 45%, var(--line)); background: radial-gradient(140% 120% at 0% 0%, color-mix(in srgb, var(--accent) 16%, transparent), transparent 65%), var(--surface); }\n.bl-stars { display: flex; gap: 4px; margin: 0 0 10px; color: #F5B83D; }\n.bl-stars svg { width: 18px; height: 18px; fill: currentColor; }\n\n/* ---- the account button in the header ---- */\n.bl-acct { position: relative; flex: none; display: flex; align-items: center; }\n.bl-acct .icon-btn svg, .bl-acct-in svg { width: 19px; height: 19px; }\n.bl-acct-in { display: inline-flex; align-items: center; gap: 8px; height: 38px; padding: 0 14px 0 11px; border-radius: 10px; border: 1px solid var(--line-strong);\n  background: var(--surface); color: var(--text); font: 600 .9rem/1 var(--font-text); text-decoration: none; transition: border-color .15s, background-color .15s; }\n.bl-acct-in:hover { border-color: var(--accent); color: var(--text); }\n.bl-acct-btn { display: inline-flex; align-items: center; gap: 8px; height: 38px; max-width: 200px; padding: 0 10px 0 4px; border-radius: 999px; border: 1px solid var(--line-strong);\n  background: var(--surface); color: var(--text); font: 600 .9rem/1 var(--font-text); cursor: pointer; transition: border-color .15s; }\n.bl-acct-btn:hover, .bl-acct.open .bl-acct-btn { border-color: var(--accent); }\n.bl-acct-btn .bl-av { box-shadow: 0 0 0 2px var(--bg); }\n.bl-acct-label { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; min-width: 0; }\n.bl-caret { width: 15px; height: 15px; flex: none; color: var(--muted); transition: transform .15s; }\n.bl-acct.open .bl-caret { transform: rotate(180deg); }\n.bl-acct-menu { position: absolute; right: 0; top: calc(100% + 8px); width: 260px; padding: 6px; background: var(--raised); border: 1px solid var(--line-strong); border-radius: 14px;\n  box-shadow: var(--shadow-l); opacity: 0; visibility: hidden; transform: translateY(-4px) scale(.98); transform-origin: top right;\n  transition: opacity .16s ease, transform .16s ease, visibility 0s linear .16s; z-index: 120; }\n.bl-acct.open .bl-acct-menu { opacity: 1; visibility: visible; transform: none; transition-delay: 0s; }\n.bl-acct-head { display: flex; align-items: center; gap: 12px; padding: 10px 10px 12px; margin-bottom: 4px; border-bottom: 1px solid var(--line); }\n.bl-acct-head strong { display: block; font-size: .98rem; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; max-width: 170px; }\n.bl-acct-head span { color: var(--muted); font-size: .84rem; }\n.bl-acct-warn { margin: 4px 6px 6px; padding: 8px 10px; border-radius: 9px; background: color-mix(in srgb, var(--bad) 13%, transparent); color: var(--bad); font-size: .82rem; font-weight: 600; }\n.bl-acct-menu a, .bl-acct-menu button { width: 100%; display: flex; align-items: center; gap: 10px; padding: 10px; border: 0; border-radius: 9px; background: transparent;\n  color: var(--text); font: 500 .92rem/1.2 var(--font-text); text-decoration: none; cursor: pointer; text-align: left; }\n.bl-acct-menu a:hover, .bl-acct-menu button:hover { background: var(--tint); }\n.bl-acct-menu svg { width: 18px; height: 18px; color: var(--muted); flex: none; }\n.bl-acct-menu [data-bl-signout] { color: var(--bad); }\n.bl-acct-menu [data-bl-signout] svg { color: var(--bad); }\n.bl-rx-err { margin-left: 8px; color: var(--bad); font-size: .82rem; }\n@media (max-width: 1180px) { .bl-acct-btn .bl-acct-label, .bl-acct-btn .bl-caret { display: none; } .bl-acct-btn { padding: 0 3px; width: 38px; justify-content: center; } }\n@media (max-width: 1180px) { .bl-acct-in { width: 38px; padding: 0; justify-content: center; } .bl-acct-in .bl-acct-label { display: none; } }\n\n/* ---- comments: profile links and reports ---- */\n.bl-c-name { color: var(--text); text-decoration: none; }\n.bl-c-name:hover { color: var(--accent-text); text-decoration: underline; }\n.bl-c > a { align-self: start; border-radius: 50%; }\n.bl-c-rep { display: inline-flex; align-items: center; gap: 5px; color: var(--muted); font-size: .84rem; }\n.bl-c-rep:hover { color: var(--bad); }\n.bl-c-rep[disabled] { opacity: .5; pointer-events: none; }\n.bl-flag { width: 14px; height: 14px; }\n.bl-rep-box:empty { display: none; }\n.bl-rep-box { margin-top: 10px; }\n.bl-rep { display: grid; gap: 8px; padding: 14px 16px; border: 1px solid var(--line-strong); border-radius: 12px; background: var(--surface); }\n.bl-rep .bl-check { font-size: .9rem; }\n.bl-rep textarea { width: 100%; box-sizing: border-box; min-height: 60px; padding: 8px 10px; border-radius: 10px; border: 1px solid var(--line-strong); background: var(--bg); color: var(--text); font: 500 .92rem/1.45 var(--font-text); resize: vertical; }\n.bl-rep-actions { display: flex; justify-content: flex-end; gap: 8px; }\n.bl-panel textarea, .bl-panel select { width: 100%; box-sizing: border-box; padding: 10px 12px; border-radius: 10px; border: 1px solid var(--line-strong); background: var(--bg); color: var(--text); font: 500 .95rem/1.45 var(--font-text); }\n.bl-panel select { height: 42px; padding: 0 12px; }\n.bl-panel textarea { resize: vertical; min-height: 72px; }\n\n/* ---- a profile ---- */\n.bl-profile { display: grid; grid-template-columns: minmax(0, 340px) minmax(0, 1fr); gap: clamp(24px, 4vw, 48px); align-items: start; max-width: 1080px; margin: 0 auto; }\n.bl-profile-card { justify-items: center; text-align: center; gap: 10px; position: sticky; top: calc(var(--head-h) + 20px); }\n.bl-profile-card .bl-av { box-shadow: 0 0 0 4px var(--surface), 0 0 0 6px color-mix(in srgb, var(--accent) 45%, transparent); }\n.bl-profile-card h1 { font: 700 1.6rem/1.15 var(--font-display); letter-spacing: -.02em; margin: 8px 0 0; overflow-wrap: anywhere; }\n.bl-gender { display: inline-flex; align-items: center; gap: 6px; padding: 3px 12px; border-radius: 999px; font-size: .82rem; font-weight: 600; background: var(--tint); }\n.bl-gender-male { color: #3E7BFA; background: color-mix(in srgb, #3E7BFA 14%, transparent); }\n.bl-gender-female { color: #E0529C; background: color-mix(in srgb, #E0529C 14%, transparent); }\n.bl-bio { margin: 4px 0 0; color: var(--text); line-height: 1.55; overflow-wrap: anywhere; }\n.bl-pstats { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; width: 100%; margin-top: 8px; padding-top: 14px; border-top: 1px solid var(--line); }\n.bl-pstats div { display: grid; gap: 2px; }\n.bl-pstats b { font: 700 1.05rem/1.2 var(--font-display); }\n.bl-pstats span { color: var(--muted); font-size: .76rem; }\n.bl-profile-main .bl-section-title { margin-top: 0; }\n.bl-pcs { display: grid; gap: 12px; }\n.bl-pc { padding: 14px 18px; border: 1px solid var(--line); border-radius: var(--radius-m); background: var(--surface); }\n.bl-pc-post { font-weight: 600; font-size: .9rem; text-decoration: none; }\n.bl-pc p { margin: 6px 0; overflow-wrap: anywhere; }\n.bl-pc .bl-muted { font-size: .84rem; }\n\n/* ---- admin: reports ---- */\n.bl-badge { display: inline-grid; place-items: center; min-width: 20px; height: 20px; padding: 0 6px; margin-left: 4px; border-radius: 999px; background: var(--bad); color: #fff; font-size: .74rem; font-weight: 700; }\n.bl-quote { margin: 8px 0; padding: 8px 14px; border-left: 3px solid var(--line-strong); background: var(--tint); border-radius: 0 10px 10px 0; overflow-wrap: anywhere; }\n.bl-rep-btns { display: grid; gap: 8px; align-content: start; flex: none; }\n@media (max-width: 860px) {\n  .bl-profile { grid-template-columns: minmax(0, 1fr); max-width: 620px; }\n  .bl-profile-card { position: static; }\n  .bl-mod-row { flex-direction: column; }\n  .bl-rep-btns { grid-auto-flow: column; justify-content: start; }\n}\n.bl-own-only[hidden] { display: none !important; }\n\n/* ---- covers for posts without a picture ---- */\n.bl-ph { position: relative; display: grid; place-items: center; aspect-ratio: 16 / 9; border-radius: var(--radius-m); overflow: hidden; border: 1px solid var(--line); text-decoration: none; color: #fff;\n  background: radial-gradient(120% 120% at 0% 0%, #8B5CF6, transparent 55%), radial-gradient(120% 120% at 100% 100%, #3E7BFA, transparent 55%), #1A1433; }\n.bl-ph-1 { background: radial-gradient(120% 120% at 100% 0%, #8B5CF6, transparent 55%), radial-gradient(120% 120% at 0% 100%, #E0529C, transparent 55%), #1E1430; }\n.bl-ph-2 { background: radial-gradient(120% 120% at 0% 100%, #8B5CF6, transparent 55%), radial-gradient(120% 120% at 100% 0%, #13A8A0, transparent 55%), #121B2E; }\n.bl-ph-3 { background: radial-gradient(120% 120% at 50% 0%, #6D28D9, transparent 60%), radial-gradient(120% 120% at 50% 100%, #3E7BFA, transparent 60%), #15152B; }\n.bl-ph::after { content: \"\"; position: absolute; inset: 0; background-image: linear-gradient(rgba(255,255,255,.06) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.06) 1px, transparent 1px); background-size: 28px 28px; mask-image: radial-gradient(closest-side, #000, transparent); }\n.bl-ph-in { position: relative; z-index: 1; display: flex; align-items: center; gap: 12px; }\n.bl-ph-in img { width: 44px; height: 44px; filter: drop-shadow(0 6px 16px rgba(0,0,0,.35)); }\n.bl-ph-in span { display: grid; text-align: left; line-height: 1.15; }\n.bl-ph-in b { font: 700 1rem var(--font-display); letter-spacing: -.01em; }\n.bl-ph-in em { font: 600 .86rem var(--font-mono); font-style: normal; opacity: .8; }\n.bl-lead-img.bl-ph .bl-ph-in img { width: 64px; height: 64px; }\n.bl-lead-img.bl-ph .bl-ph-in b { font-size: 1.4rem; }\n.bl-lead-img.bl-ph .bl-ph-in em { font-size: 1rem; }\n.bl-row-img.bl-ph .bl-ph-in { gap: 0; }\n.bl-row-img.bl-ph .bl-ph-in span { display: none; }\n.bl-row-img.bl-ph .bl-ph-in img { width: 32px; height: 32px; }\n\n/* ---- likes and comments under a story ---- */\n.bl-stats { display: inline-flex; gap: 12px; color: var(--muted); font-size: .84rem; }\n.bl-stats span { display: inline-flex; align-items: center; gap: 4px; }\n.bl-stats svg { width: 14px; height: 14px; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }\n\n/* ---- comments as cards ---- */\n.bl-comment-list { display: grid; gap: 12px; }\n.bl-c { padding: 16px 18px; border: 1px solid var(--line); border-top: 1px solid var(--line); border-radius: var(--radius-m); background: var(--surface); }\n.bl-c-gone { background: transparent; border-style: dashed; }\n.bl-c header { display: flex; align-items: baseline; flex-wrap: wrap; gap: 4px 6px; }\n.bl-c-text { font-size: .98rem; line-height: 1.6; margin: 6px 0 10px; }\n.bl-c footer { gap: 8px; flex-wrap: wrap; }\n.bl-c-act { display: inline-flex; align-items: center; gap: 5px; height: 28px; padding: 0 10px; border: 1px solid transparent; border-radius: 999px; background: transparent;\n  color: var(--muted); font: 600 .8rem/1 var(--font-text); cursor: pointer; }\n.bl-c-act:hover { background: var(--tint); color: var(--text); }\n.bl-c-rep:hover, .bl-c-del:hover, .bl-c-del.sure { color: var(--bad); background: color-mix(in srgb, var(--bad) 10%, transparent); }\n.bl-c footer .bl-rx + .bl-c-act { margin-left: 4px; }\n.bl-c footer .bl-c-del, .bl-c footer .bl-c-rep { margin-left: auto; }\n.bl-comment-form { margin-bottom: 16px; }\n.bl-c-new { padding: 16px 18px; border: 1px solid var(--line); border-radius: var(--radius-m); background: var(--surface); }\n.bl-join { display: grid; grid-template-columns: 44px minmax(0, 1fr) auto; gap: 14px; align-items: center; padding: 16px 18px; border-radius: var(--radius-m);\n  border: 1px solid color-mix(in srgb, var(--accent) 35%, var(--line)); background: radial-gradient(120% 140% at 0% 0%, color-mix(in srgb, var(--accent) 14%, transparent), transparent 60%), var(--surface); }\n.bl-join-ico { display: grid; place-items: center; width: 44px; height: 44px; border-radius: 12px; background: var(--accent); color: var(--on-accent); }\n.bl-join-ico svg, .bl-empty-c svg { width: 22px; height: 22px; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linejoin: round; }\n.bl-join > div > strong { display: block; font-size: 1rem; }\n.bl-join > div > span { color: var(--muted); font-size: .9rem; }\n.bl-join .bl-join-ico { color: var(--on-accent); }\n.bl-join-btns { display: flex; gap: 8px; flex-wrap: wrap; }\n.bl-sort { margin-left: auto; display: inline-flex; gap: 2px; padding: 3px; border-radius: 10px; background: var(--tint); border: 1px solid var(--line); }\n.bl-sort button { height: 28px; padding: 0 12px; border: 0; border-radius: 7px; background: transparent; color: var(--muted); font: 600 .8rem var(--font-text); cursor: pointer; }\n.bl-sort button.on { background: var(--surface); color: var(--text); box-shadow: 0 1px 2px rgba(0,0,0,.2); }\n.bl-empty-c { display: grid; justify-items: center; gap: 4px; padding: 28px 16px; border: 1px dashed var(--line-strong); border-radius: var(--radius-m); color: var(--muted); text-align: center; }\n.bl-empty-c svg { width: 28px; height: 28px; margin-bottom: 4px; }\n.bl-empty-c strong { color: var(--text); }\n@media (max-width: 640px) { .bl-join { grid-template-columns: 40px minmax(0, 1fr); } .bl-join-btns { grid-column: 1 / -1; } .bl-join-btns .btn { flex: 1; justify-content: center; } }\n/* tiles: the same width for each, with a line between them */\n.bl-tiles { --tg: clamp(16px, 2.4vw, 28px); gap: var(--tg); }\n.bl-tile { position: relative; }\n.bl-tile + .bl-tile { border-left: 0; padding-left: 0; }\n.bl-tile + .bl-tile::before { content: \"\"; position: absolute; top: 0; bottom: 0; left: calc(var(--tg) / -2); border-left: 1px solid var(--line); }\n@media (max-width: 760px) { .bl-tile + .bl-tile::before { display: none; } .bl-tile + .bl-tile { border-top: 1px solid var(--line); padding-top: 18px; } }\n\n/* ---- 2026-12: own colours, replies, countries, translations, the maintainer ---- */\n.bl-av-h { background: radial-gradient(120% 120% at 20% 10%, hsl(var(--h) 92% 72%), transparent 60%), linear-gradient(140deg, hsl(var(--h) 82% 60%), hsl(calc(var(--h) + 48) 76% 42%)); box-shadow: inset 0 0 0 1px rgba(255,255,255,.18); }\n.bl-av-official { place-items: center; background: linear-gradient(140deg, #8B5CF6, #5B21B6); }\n.bl-av-official img { width: 70%; margin: 0; }\n.bl-cc { display: inline-flex; align-items: center; gap: 5px; padding: 1px 8px 1px 6px; border-radius: 999px; background: var(--tint); color: var(--muted); font-size: .78rem; font-weight: 600; white-space: nowrap; }\n.bl-flag-e { font-size: .95rem; line-height: 1; font-family: \"Twemoji Mozilla\", \"Apple Color Emoji\", \"Segoe UI Emoji\", \"Noto Color Emoji\", sans-serif; }\n.bl-badge { display: inline-flex; align-items: center; gap: 3px; margin-left: 6px; padding: 1px 8px 1px 5px; border-radius: 999px; background: color-mix(in srgb, var(--accent) 16%, transparent); color: var(--accent-text); font-size: .74rem; font-weight: 700; vertical-align: 1px; }\n.bl-badge svg { width: 13px; height: 13px; fill: none; stroke: currentColor; stroke-width: 3; stroke-linecap: round; stroke-linejoin: round; }\n.bl-c-official { border-color: color-mix(in srgb, var(--accent) 45%, var(--line)); background: linear-gradient(180deg, color-mix(in srgb, var(--accent) 8%, var(--surface)), var(--surface)); }\n.bl-replies { display: grid; gap: 10px; margin-top: 12px; padding-left: 14px; border-left: 2px solid color-mix(in srgb, var(--accent) 30%, var(--line)); }\n.bl-c.bl-c-reply { grid-template-columns: 32px minmax(0, 1fr); padding: 12px 14px; background: var(--bg); }\n.bl-c.bl-c-reply.bl-c-official { background: linear-gradient(180deg, color-mix(in srgb, var(--accent) 8%, var(--bg)), var(--bg)); }\n.bl-reply-box:empty, .bl-rep-box:empty { display: none; }\n.bl-reply-form { display: grid; grid-template-columns: 32px minmax(0, 1fr); gap: 10px; margin-top: 10px; animation: bl-in .22s var(--ease, ease) both; }\n.bl-reply-form textarea { width: 100%; min-height: 64px; padding: 9px 12px; border-radius: 12px; border: 1px solid var(--line-strong); background: var(--bg); color: var(--text); font: 500 .93rem/1.5 var(--font-text); resize: vertical; }\n.bl-reply-form .bl-c-actions { justify-content: flex-end; gap: 8px; }\n.bl-tr { display: inline-flex; align-items: center; gap: 5px; margin: -4px 0 8px; padding: 0; border: 0; background: none; color: var(--accent-text); font: 600 .8rem/1.4 var(--font-text); cursor: pointer; }\n.bl-tr:hover { text-decoration: underline; }\n.bl-tr[disabled] { opacity: .6; cursor: progress; }\n.bl-rx-info { color: var(--muted); }\n.bl-pic-row { display: flex; align-items: center; gap: 16px; }\n.bl-pic-row p { margin: 0 0 8px; }\n.bl-nouser { max-width: 560px; margin: 0 auto; text-align: center; padding: 40px 28px; display: grid; justify-items: center; gap: 10px; }\n.bl-nouser h1 { margin: 8px 0 0; font-size: clamp(1.5rem, 3vw, 2rem); }\n.bl-nouser p { margin: 0; max-width: 46ch; }\n.bl-nouser .btn-row { justify-content: center; margin-top: 10px; }\n.bl-mod-row.official { border-color: color-mix(in srgb, var(--accent) 45%, var(--line)); }\n.bl-admin-reply { margin-top: 10px; }\n.bl-admin-reply textarea { width: 100%; padding: 8px 10px; border-radius: 10px; border: 1px solid var(--line-strong); background: var(--bg); color: var(--text); font: inherit; }\n@keyframes bl-in { from { opacity: 0; transform: translateY(-4px); } to { opacity: 1; transform: none; } }\n@media (max-width: 560px) {\n  .bl-replies { padding-left: 8px; margin-left: -46px; }\n  .bl-c { padding: 14px; gap: 10px; }\n  .bl-c.bl-c-reply { padding: 10px 12px; }\n  .bl-cc-n { display: none; }\n  .bl-cc { padding: 1px 5px; }\n  .bl-c footer .bl-c-del, .bl-c footer .bl-c-rep { margin-left: 0; }\n  .bl-c-act { padding: 0 8px; }\n}\n";

const SITE = "https://choutes.com";
const HOST = "https://blog.choutes.com";
const TEAM = "red-feather-63c2.cloudflareaccess.com";
const DISCORD = "https://discord.gg/nYdsKv7Fra";
const V = "13";                      // version of the client files and of the edge cache keys
const TERMS_DATE = "4 December 2026";    // the Terms of Use and the Privacy Policy that a new account accepts
const DAY = 86400;
const AVATAR_POSES = ["stand", "wave", "celebrate", "explorer"];
const AVATAR_COLOURS = ["violet", "blue", "teal", "green", "orange", "pink"];
const SECURITY = {
  "strict-transport-security": "max-age=31536000",
  "x-content-type-options": "nosniff",
  "referrer-policy": "strict-origin-when-cross-origin",
  "permissions-policy": "camera=(), microphone=(), geolocation=(), payment=(), usb=(), serial=(), bluetooth=(), hid=(), display-capture=(), interest-cohort=()",
  "x-frame-options": "SAMEORIGIN",
  "cross-origin-opener-policy": "same-origin-allow-popups",
  "x-permitted-cross-domain-policies": "none",
};
// The cookies: "__Host-" keeps them on blog.choutes.com only, over HTTPS; Strict: never sent by other websites.
const SESSION = "__Host-cb_session", ANON = "__Host-cb_anon";

// ---- small helpers -------------------------------------------------------------------------------
const now = () => Math.floor(Date.now() / 1000);
function esc(s) {
  return String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}
// Chinese (Simplified) of the texts of the pages; a text without one is shown in English.
const ZH = {"3 to 20 letters, digits, or _. It cannot be changed later; your display name can.":"3 到 20 个字母、数字或 _。之后无法更改；显示名称可以更改。","Account settings":"账户设置","Already have an account?":"已经有账户？","Also delete all my comments (otherwise they stay, shown as “Deleted account”).":"同时删除我的所有评论（否则它们会保留，显示为“已删除的账户”）。","An account made before passwords came signs in once with its token in the password field, then sets a password.":"在引入密码之前创建的账户，需要先在密码框中输入其令牌登录一次，然后设置密码。","An account that is not used for 30 days is deleted by itself. You can also delete it now.":"30 天未使用的账户会被自动删除。您也可以现在删除它。","At least 10 characters. Not your username, not an easy one, and not one used on other websites.":"至少 10 个字符。不要使用您的用户名、简单的密码，或在其他网站使用过的密码。","At least 10 characters; not your username.":"至少 10 个字符；不能是您的用户名。","Back to the news":"返回新闻","Be the first to say what you think.":"成为第一个发表看法的人。","Bio":"个人简介","Cancel":"取消","Change the password":"更改密码","Changing it signs out your other devices.":"更改后，您的其他设备会退出登录。","Comment":"评论","Comments":"评论","Comments of deleted accounts stay, shown as “Deleted account”.":"已删除账户的评论会保留，显示为“已删除的账户”。","Continue":"继续","Copied":"已复制","Copy":"复制","Copy link":"复制链接","Copy the address":"复制地址","Create account":"创建账户","Create an account":"创建账户","Delete":"删除","Delete for good?":"永久删除？","Delete it for good: press again":"永久删除：再按一次","Delete my account":"删除我的账户","Delete the account":"删除账户","Deleted account":"已删除的账户","Display name":"显示名称","Download":"下载","Download Choutes Project":"下载 Choutes Project","E-mail (optional)":"电子邮件（可选）","Edit my profile":"编辑我的个人资料","Fair: a longer one is safer":"一般：更长会更安全","Fill in every field.":"请填写所有字段。","Follow the news":"关注新闻","Gender":"性别","Good":"良好","Good to know":"须知","I am 13 years old or older.":"我已年满 13 岁。","I have read and agree to the <a href=\"https://choutes.com/terms.html#news\" target=\"_blank\" rel=\"noopener\">Terms of Use</a>, including the rules for comments, and the <a href=\"https://choutes.com/privacy.html#news\" target=\"_blank\" rel=\"noopener\">Privacy Policy</a>.":"我已阅读并同意<a href=\"https://choutes.com/terms.html#news\" target=\"_blank\" rel=\"noopener\">使用条款</a>（包括评论规则）和<a href=\"https://choutes.com/privacy.html#news\" target=\"_blank\" rel=\"noopener\">隐私政策</a>。","I have saved my recovery key.":"我已保存恢复密钥。","In the feed now":"订阅源中的内容","Join the conversation":"加入讨论","Just now":"刚刚","Latest":"最新","Latest comments":"最新评论","Lets you sign in with it instead of the username. Never shown to others; no mail is sent.":"可以用它代替用户名登录。不会显示给其他人；不会发送任何邮件。","Link copied":"链接已复制","Loading the comments…":"正在加载评论…","Loading…":"正在加载…","Lost your recovery key? Make a new one; the old one stops working.":"丢失了恢复密钥？生成一个新的；旧的会失效。","Make a new recovery key":"生成新的恢复密钥","More news":"更多新闻","My profile":"我的个人资料","New versions, updates, and what is coming":"新版本、更新以及即将推出的内容","Newer":"较新","Newest":"最新","News":"新闻","No account yet?":"还没有账户？","No comments yet":"还没有评论","No comments yet.":"还没有评论。","No links. Shown on your profile.":"不能包含链接。显示在您的个人资料中。","No post matches your search.":"没有与您的搜索匹配的文章。","No posts yet.":"还没有文章。","Official":"官方","Older":"较旧","Older news":"较早的新闻","Only the maintainer sees reports. The writer is not told who reported.":"只有维护者能看到举报。评论者不会知道是谁举报的。","Only to sign in when you forget your username. Never shown, and no mail is sent.":"仅在您忘记用户名时用于登录。不会显示，也不会发送任何邮件。","Optional. When chosen, it is shown on your profile.":"可选。选择后会显示在您的个人资料中。","PNG, JPEG, or WebP only.":"仅限 PNG、JPEG 或 WebP。","PNG, JPEG, or WebP, at most 500 KB.":"PNG、JPEG 或 WebP，最大 500 KB。","Page not found":"找不到页面","Password":"密码","Picture":"头像","Profile":"个人资料","Rate Choutes Project":"为 Choutes Project 评分","Read the story":"阅读全文","Reading needs no account. With one you can join in:":"阅读无需账户。有了账户，您可以参与：","Recovery key":"恢复密钥","Remembered it?":"想起来了？","Remove the picture":"移除头像","Reply":"回复","Report":"举报","Report a problem":"报告问题","Report this comment":"举报这条评论","Save":"保存","Saved.":"已保存。","Search":"搜索","See all news":"查看所有新闻","Send the report":"发送举报","Set a password":"设置密码","Set the new password":"设置新密码","Set the password":"设置密码","Sign in":"登录","Sign in or create an account":"登录或创建账户","Sign in to comment and to have your own profile. Liking and disliking works without an account. A username and a password are enough; an e-mail address is optional.":"登录后即可评论并拥有自己的个人资料。点赞和点踩无需账户。只需用户名和密码；电子邮件地址是可选的。","Sign in to comment. Liking and disliking works without an account.":"登录后即可评论。点赞和点踩无需账户。","Sign in to reply.":"登录后即可回复。","Sign in to report a comment.":"登录后即可举报评论。","Sign out":"退出登录","Something went wrong. Try again.":"出了点问题。请重试。","Strong":"强","Thank you. The maintainer will look at it.":"谢谢。维护者会进行查看。","The account is deleted.":"账户已删除。","The comments cannot be loaded right now.":"暂时无法加载评论。","The fastest way is the #bug-reports channel on Discord. GitHub issues work too.":"最快的方式是 Discord 上的 #bug-reports 频道。也可以使用 GitHub issues。","The newest version of Choutes Project.":"Choutes Project 的最新版本。","The old recovery key does not work any more.":"旧的恢复密钥已失效。","The password is changed.":"密码已更改。","The password is set.":"密码已设置。","The picture is removed.":"头像已移除。","The picture is saved.":"头像已保存。","The two passwords are not the same.":"两次输入的密码不一致。","This is the RSS feed of the news of Choutes Project. Add its address to a feed reader app, and every new post appears there by itself. No account and no e-mail are needed.":"这是 Choutes Project 新闻的 RSS 订阅源。将其地址添加到订阅阅读器应用中，每篇新文章都会自动出现在那里。无需账户，也无需电子邮件。","This is your recovery key. If you forget your password, it is the only way back into the account. Save it now in a password manager or write it down: it is shown only this once, and nobody can send it to you.":"这是您的恢复密钥。如果忘记密码，这是重新进入账户的唯一方法。请立即将其保存在密码管理器中或抄写下来：它只会显示这一次，也没有人能发送给您。","This page does not exist. <a href=\"/\">See all news</a>.":"此页面不存在。<a href=\"/\">查看所有新闻</a>。","This user does not exist":"此用户不存在","Tick both boxes to create the account.":"请勾选两个复选框以创建账户。","Too short":"太短","Top":"热门","Top stories":"热门文章","Translate to English":"翻译成中文","Translated by Workers AI · Show the original":"由 Workers AI 翻译 · 显示原文","Tried it? A review on SourceForge takes a minute and helps other people find Choutes Project.":"用过了吗？在 SourceForge 上写一条评价只需一分钟，还能帮助其他人发现 Choutes Project。","Upload a picture":"上传头像","Upload another picture":"上传另一张头像","Uploading…":"正在上传…","Username:":"用户名：","View the XML":"查看 XML","Wait for the check that you are a person to finish, then try again.":"请等待人机验证完成，然后重试。","Was this helpful?":"这篇文章有帮助吗？","Without a picture of your own, your account has its own colour that no account next to it has.":"没有自己的头像时，您的账户会有一种专属颜色，与相邻的账户都不同。","Write a review":"撰写评价","You already reacted from this connection; your earlier choice was changed.":"您已经从此网络连接做出过反应；之前的选择已被更改。","You reported this comment already. Thank you.":"您已经举报过这条评论。谢谢。","Your account":"您的账户","Your account for the news":"您的新闻账户","Your account is ready":"您的账户已就绪","Your account was made with a token. From now on you sign in with a password; the token stays your recovery key.":"您的账户是用令牌创建的。从现在起您使用密码登录；令牌仍是您的恢复密钥。","Your new recovery key":"您的新恢复密钥","Your own picture.":"您自己的头像。","comments":"条评论","likes received":"获得的赞","member since":"注册于","updated":"更新于","was never made, or the account was deleted: by its owner, by the system after 30 days without use, or by the maintainer.":"从未被创建，或该账户已被删除：被其所有者删除、因 30 天未使用被系统删除，或被维护者删除。","Reset password":"重置密码","Welcome back":"欢迎回来","Sign in with your username or e-mail address, and your password.":"使用您的用户名或电子邮件地址以及密码登录。","Username or e-mail":"用户名或电子邮件","Create one":"创建一个","Forgot the password?":"忘记密码？","Comment on the posts":"评论文章","Ask about an update, or tell what you see on your computer.":"询问有关更新的问题，或分享您在电脑上看到的情况。","Like or dislike":"点赞或点踩","Posts and comments, so the useful ones stand out.":"文章和评论，让有用的内容脱颖而出。","Your own name and picture":"您自己的名字和头像","Your own picture (at most 500 KB), or a colour that is only your account's.":"您自己的头像（最大 500 KB），或您账户专属的颜色。","E-mail is optional":"电子邮件是可选的","A username and a password are enough; with an e-mail address you can also sign in with it. No mail is ever sent: keep the recovery key, it is the only way back when you forget the password.":"只需用户名和密码；提供电子邮件地址后也可以用它登录。网站从不发送邮件：请保存好恢复密钥，忘记密码时这是唯一的找回方法。","30 days":"30 天","An account not used for 30 days is deleted by itself; its comments stay, as “Deleted account”.":"30 天未使用的账户会被自动删除；其评论会保留，显示为“已删除的账户”。","Be kind":"友善待人","A rude comment is not posted and blocks comments for 7 days; again within a year, for a year.":"粗鲁的评论不会发布，并会被禁止评论 7 天；一年内再次违规，则禁止一年。","Found a problem?":"发现问题？","Reports are solved fastest in #bug-reports on <a href=\"https://discord.gg/nYdsKv7Fra\" target=\"_blank\" rel=\"noopener\">Discord</a>.":"在 <a href=\"https://discord.gg/nYdsKv7Fra\" target=\"_blank\" rel=\"noopener\">Discord</a> 的 #bug-reports 频道中报告，问题解决得最快。","Your data":"您的数据","What is kept is in the <a href=\"https://choutes.com/privacy.html\">Privacy Policy</a>. The IP address is seen only by the maintainer, against spam; no tracking, no advertising.":"保留哪些信息见<a href=\"https://choutes.com/privacy.html\">隐私政策</a>。IP 地址只有维护者能看到，用于阻止垃圾信息；没有跟踪，没有广告。","News &amp; Updates":"新闻与更新","News & Updates":"新闻与更新"};
const ZH_UNESC = (x) => String(x).replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
function t3(en, ms, zh) { return `<span lang="en" data-hz>${en}</span><span lang="ms">${ms}</span><span lang="zh">${zh}</span>`; }
function t(en, ms) {
  const z = ZH[en] || ZH[ZH_UNESC(en)];
  if (z) return `<span lang="en" data-hz>${en}</span><span lang="ms">${ms}</span><span lang="zh">${z}</span>`;
  return `<span lang="en">${en}</span><span lang="ms">${ms}</span>`;
}
function json(body, status, extra) {
  return new Response(JSON.stringify(body), { status: status || 200, headers: {
    "content-type": "application/json; charset=utf-8", "cache-control": "no-store", ...SECURITY, ...(extra || {}) } });
}
function fail(status, en, ms, more) { return json({ error: en, error_ms: ms || en, ...(more || {}) }, status); }
async function sha256(text) {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return [...new Uint8Array(d)].map((b) => b.toString(16).padStart(2, "0")).join("");
}
function randomBytes(n) { const a = new Uint8Array(n); crypto.getRandomValues(a); return a; }
function b64url(bytes) { return btoa(String.fromCharCode(...bytes)).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); }
const B32 = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";   // no I, O, 0, 1: easy to copy by hand
function newToken() {
  const b = randomBytes(32);
  let s = "";
  for (let i = 0; i < 32; i++) s += B32[b[i] % 32];
  return s.match(/.{4}/g).join("-");
}
function normToken(s) { return String(s || "").toUpperCase().replace(/[^A-Z0-9]/g, "").match(/.{1,4}/g)?.join("-") || ""; }
function dateText(sec) {
  const d = new Date(sec * 1000);
  const en = d.toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "Asia/Kuala_Lumpur" });
  const ms = d.toLocaleDateString("ms-MY", { day: "numeric", month: "long", year: "numeric", timeZone: "Asia/Kuala_Lumpur" });
  const zh = d.toLocaleDateString("zh-CN", { day: "numeric", month: "long", year: "numeric", timeZone: "Asia/Kuala_Lumpur" });
  return t3(esc(en), esc(ms), esc(zh));
}
// When a post was written, the way search engines show it: "2 hours ago", "3 days ago", "2 weeks ago";
// after 30 days the date. The page updates it every minute (data-ts).
function ago(sec) {
  const s = Math.max(0, now() - sec);
  const ZHU = { minit: "分钟", jam: "小时", hari: "天", minggu: "周" };
  const n = (v, one, many, ms) => t3(`${v} ${v === 1 ? one : many} ago`, `${v} ${ms} lalu`, `${v} ${ZHU[ms]}前`);
  let text;
  if (s < 60) text = t("Just now", "Baru sahaja");
  else if (s < 3600) text = n(Math.floor(s / 60), "minute", "minutes", "minit");
  else if (s < DAY) text = n(Math.floor(s / 3600), "hour", "hours", "jam");
  else if (s < 7 * DAY) text = n(Math.floor(s / DAY), "day", "days", "hari");
  else if (s < 30 * DAY) text = n(Math.floor(s / (7 * DAY)), "week", "weeks", "minggu");
  else text = dateText(sec);
  return `<time datetime="${new Date(sec * 1000).toISOString().slice(0, 10)}" data-ts="${sec}">${text}</time>`;
}
// A change (POST) must come from a page of blog.choutes.com itself: never from another website.
function sameOrigin(request) {
  const o = request.headers.get("origin"), site = request.headers.get("sec-fetch-site");
  if (site && site !== "same-origin") return false;
  return o ? o === HOST : !site;
}
// Names and texts: no invisible characters, and no characters that turn the direction of the text around.
function clean(s) { return String(s == null ? "" : s).normalize("NFC").replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F\u200B-\u200F\u202A-\u202E\u2060-\u2069\uFEFF]/g, ""); }

// ---- rude words ------------------------------------------------------------------------------------
// Whole words (after the letters are normalised), and a few that are rude inside any word.
const RUDE_WORDS = new Set([
  "fuck", "fucks", "fucked", "fucker", "fuckers", "fucking", "fuckin", "fck", "fk", "fuk", "fking", "motherfucker", "wtf", "stfu",
  "shit", "shits", "shitty", "bullshit", "bitch", "bitches", "bastard", "bastards", "asshole", "assholes", "arsehole", "dick", "dickhead",
  "cunt", "cunts", "pussy", "whore", "slut", "retard", "retarded", "nigger", "nigga", "faggot", "fag", "twat", "wanker", "cocksucker",
  "bodoh", "bodo", "bodohnya", "sial", "celaka", "puki", "pukimak", "pantat", "lancau", "kimak", "bangsat", "butoh", "sundal", "keparat",
  "bangang", "bengap", "bahalol", "lahanat", "jubur", "pundek", "haramjadah", "bongok", "pepek", "jalang", "pelacur", "tolol", "goblok",
  "kontol", "memek", "ngentot", "sialan", "brengsek", "kampret", "babi kau", "kau babi", "dasar babi", "haram jadah",
]);
const RUDE_INSIDE = ["fuck", "motherf", "pukimak", "lancau", "ngentot", "kontol", "nigger", "cocksuck", "haramjadah"];
const LEET = { "0": "o", "1": "i", "3": "e", "4": "a", "5": "s", "7": "t", "8": "b", "@": "a", "$": "s", "!": "i", "+": "t" };
function rude(text) {
  const low = String(text || "").toLowerCase().normalize("NFKD").replace(/[\u0300-\u036f]/g, "");
  const leet = low.replace(/[01345789@$+]|!(?=[a-z])/g, (c) => LEET[c]);
  // Letters spread out (f.u.c.k, f u c k) are joined; long repeats are shortened (fuuuuck).
  const joined = leet.replace(/\b([a-z])[^a-z\s]*\s*[^a-z\s]*(?=[a-z]\b)/g, "$1").replace(/([a-z])\1{2,}/g, "$1$1");
  const words = joined.split(/[^a-z]+/).filter(Boolean);
  const once = words.map((w) => w.replace(/([a-z])\1+/g, "$1"));
  for (const list of [words, once]) {
    for (let i = 0; i < list.length; i++) {
      const w = list[i];
      if (RUDE_WORDS.has(w) || RUDE_INSIDE.some((r) => w.includes(r))) return true;
      if (i + 1 < list.length && RUDE_WORDS.has(w + " " + list[i + 1])) return true;
    }
  }
  return false;
}

// ---- spam, promotion, gambling, and nonsense -------------------------------------------------------
// Texts are normalised first: NFKC turns "fancy" letters (𝐒𝐋𝐎𝐓, ｓｌｏｔ) into plain ones, accents go, leet digits
// become letters, and letters spread out with spaces or dots (s l o t, s.l.o.t) are joined.
function flat(text) {
  const low = String(text || "").normalize("NFKC").toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, "");
  return low.replace(/\b([a-z])[\s.\-_*]+(?=[a-z]\b)/g, "$1");
}
// Words that are always promotion of gambling, betting, scams, adult content, drugs, or other haram things.
const BANNED = [
  // gambling and betting (English, Malay, Indonesian)
  "judi", "judol", "berjudi", "perjudian", "situs gacor", "gacor hari ini", "link gacor", "maxwin", "max win", "slot online", "slot gacor", "situs slot", "judi slot", "agen slot", "bandar slot",
  "slot88", "slot 88", "slot777", "scatter hitam", "mahjong ways", "gates of olympus", "sweet bonanza", "pragmatic play", "rtp live", "rtp slot", "bocoran rtp",
  "togel", "toto 4d", "toto4d", "4d result", "keputusan 4d", "nombor ekor", "magnum 4d", "damacai", "sportstoto", "sbobet", "taruhan", "bandar bola", "agen bola",
  "judi bola", "parlay", "casino", "kasino", "online casino", "live casino", "baccarat", "roulette", "poker online", "sabung ayam", "bet365", "1xbet", "online betting", "betting site", "sports betting",
  "freebet", "free bet", "free credit", "kredit percuma", "mega888", "918kiss", "pussy888", "xe88", "joker123", "live22", "evo888", "rollex11", "ace333",
  "deposit pulsa", "depo 10k", "wd lancar", "withdraw lancar", "jackpot", "link alternatif", "daftar sekarang", "gampang menang", "pasti menang", "anti rungkad",
  // money scams and selling
  "pinjaman peribadi", "pinjaman segera", "pinjol", "ah long", "along loan", "loan approve", "fast loan", "forex signal", "crypto signal", "investment plan",
  "double your money", "gandakan wang", "skim cepat kaya", "binary option", "airdrop claim", "claim your reward", "work from home and earn", "earn money fast",
  "jana pendapatan", "buy followers", "beli followers", "jual akaun", "jual followers", "promo code", "kod promo", "use my code", "referral code", "kod rujukan",
  // adult content, drugs, alcohol and other haram things
  "onlyfans", "porn", "porno", "xxx", "bokep", "lucah", "video lucah", "sex video", "escort", "pelacur", "open bo", "sugar daddy", "sugar baby", "hookup",
  "ganja", "dadah", "syabu", "sabu sabu", "methamphetamine", "cocaine", "heroin", "pil khayal", "weed for sale", "jual arak", "beli arak", "jual vape",
  // Chinese
  "赌博", "博彩", "赌场", "娱乐城", "彩票", "百家乐", "老虎机", "下注", "色情", "约炮", "裸聊", "援交", "贷款", "代购", "刷单", "加微信", "加我微信", "威信", "微信号", "加群",
];
const BANNED_FLAT = BANNED.map((w) => flat(w));
// The same, written without spaces or with letters spread out (s l o t g a c o r, slot-gacor).
const COMPACT = ["slotgacor", "situsslot", "judislot", "judionline", "judibola", "agenslot", "mega888", "918kiss", "pussy888", "joker123", "linkalternatif",
  "rtpslot", "rtplive", "slot88", "slot777", "togel", "sbobet", "freecredit", "kreditpercuma", "onlyfans", "situsjudi", "bandarjudi", "scatterhitam", "gatesofolympus"];
const LINK = /(https?:\/\/|www\.|\b[a-z0-9-]{2,}\.(com|net|org|xyz|io|me|ly|gg|co|my|id|top|vip|bet|win|club|site|online|shop|store|link|app|tk|ru|cn|info|biz|live|pro|asia|cc|ws|to|in)\b|t\.me\/|wa\.me\/|bit\.ly|tinyurl|linktr\.ee|s\.id\/)/i;
const ALLOWED_LINK = /^(https?:\/\/)?([a-z0-9-]+\.)*(choutes\.com|github\.com\/choutes-project|discord\.gg\/nydskv7fra|archlinux\.org|kde\.org|flathub\.org)(\/\S*)?$/i;
const CONTACT = /(whats\s*app|telegram|wechat|line\s*id|\bwa\s*:|\bdm\s+me\b|pm\s+me|contact\s+me|hubungi\s+(saya|kami)|call\s+me|wasap)/i;
const PHONE = /(\+\d[\d\s-]{8,}\d|\b0\d{1,2}[\s-]?\d{3,4}[\s-]?\d{4}\b)/;

// A reason why a text cannot be posted, or null. [English, Malay]
function moderate(text) {
  const f = flat(text);
  const words = f.split(/[^\p{L}\p{N}]+/u).filter(Boolean);
  // promotion, gambling, scams, adult content, drugs
  for (const w of BANNED_FLAT) {
    if (/^[\x00-\x7f]+$/.test(w) ? new RegExp(`(^|[^a-z0-9])${w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}([^a-z0-9]|$)`).test(f) : f.includes(w))
      return ["Promotion, gambling, betting, scams, adult content, and other forbidden content are not allowed.", "Promosi, perjudian, pertaruhan, penipuan, kandungan lucah dan kandungan terlarang lain tidak dibenarkan.", "promo"];
  }
  const compact = f.replace(/[^a-z0-9]/g, "");
  if (COMPACT.some((w) => compact.includes(w)))
    return ["Promotion, gambling, betting, scams, adult content, and other forbidden content are not allowed.", "Promosi, perjudian, pertaruhan, penipuan, kandungan lucah dan kandungan terlarang lain tidak dibenarkan.", "promo"];
  // links: only to Choutes Project, GitHub of Choutes Project, Arch Linux, KDE, and Flathub
  const links = String(text).match(/\S*(https?:\/\/|www\.)\S+|\S+\.[a-z]{2,6}\/\S*|\S+\.(com|net|org|xyz|io|me|ly|gg|co|my|id|top|vip|bet|win|club|site|online|shop|store|link|app|tk|ru|cn|info|biz|live|pro|asia|cc|ws|to|in)\b\S*/gi) || [];
  if (links.some((l) => !ALLOWED_LINK.test(l.replace(/[).,!?]+$/, "")))) return ["Links are not allowed in comments, except to Choutes Project, GitHub, Arch Linux, KDE, and Flathub.", "Pautan tidak dibenarkan dalam ulasan, kecuali ke Choutes Project, GitHub, Arch Linux, KDE dan Flathub.", "link"];
  if (CONTACT.test(f) || PHONE.test(String(text)))
    return ["Phone numbers and requests to contact someone outside the news are not allowed.", "Nombor telefon dan ajakan untuk dihubungi di luar laman berita tidak dibenarkan.", "contact"];
  // nonsense: long repeats, keyboard mashing, the same word again and again, only symbols
  const letters = (String(text).match(/\p{L}/gu) || []).length;
  if (letters < 2) return ["Write a comment with words, not only symbols or numbers.", "Tulis ulasan dengan perkataan, bukan simbol atau nombor sahaja.", "nonsense"];
  if (/(.)\1{7,}/u.test(String(text).replace(/\s/g, ""))) return ["This comment looks like nonsense (one character repeated many times).", "Ulasan ini kelihatan mengarut (satu aksara diulang berkali-kali).", "nonsense"];
  const latin = words.filter((w) => /^[a-z]+$/.test(w));
  const mash = latin.filter((w) => w.length >= 6 && (!/[aeiouy]/.test(w) || /[bcdfghjklmnpqrstvwxz]{6,}/.test(w)));
  if (latin.length && mash.length / latin.length > 0.34) return ["This comment looks like nonsense. Write words that other readers can understand.", "Ulasan ini kelihatan mengarut. Tulis perkataan yang boleh difahami pembaca lain.", "nonsense"];
  for (let i = 0; i + 3 < words.length; i++) if (words[i] === words[i + 1] && words[i] === words[i + 2] && words[i] === words[i + 3])
    return ["This comment repeats the same word again and again.", "Ulasan ini mengulang perkataan yang sama berkali-kali.", "nonsense"];
  const upper = (String(text).match(/[A-Z]/g) || []).length;
  if (letters > 30 && upper / letters > 0.8) return ["Please do not write the whole comment in capital letters.", "Tolong jangan tulis seluruh ulasan dengan huruf besar.", "nonsense"];
  return null;
}
// The language of a text, for the translation: zh (Chinese characters), ms (Malay words), else en.
const MS_WORDS = new Set(["yang", "dan", "tak", "tidak", "saya", "aku", "ini", "itu", "untuk", "dengan", "boleh", "sudah", "dah", "nak", "mahu", "akan", "ada", "kenapa",
  "macam", "mana", "bila", "juga", "lagi", "sangat", "terima", "kasih", "bagus", "cantik", "kami", "kita", "awak", "anda", "dia", "pun", "jadi", "kalau", "tapi", "tetapi",
  "sebab", "kerana", "pada", "dalam", "dari", "daripada", "ke", "di", "ni", "tu", "lah", "kan", "betul", "baru", "baharu", "lama", "semua", "apa", "siapa", "selepas"]);
function langOf(text) {
  const s = String(text || "");
  if ((s.match(/[㐀-鿿]/g) || []).length >= 2) return "zh";
  const w = s.toLowerCase().split(/[^a-z]+/).filter(Boolean);
  const m = w.filter((x) => MS_WORDS.has(x)).length;
  return w.length && m / w.length >= 0.2 ? "ms" : "en";
}

// ---- Markdown (posts written on /admin) ------------------------------------------------------------
function inline(s) {
  // s is already escaped
  s = s.replace(/`([^`]+)`/g, "<code>$1</code>");
  s = s.replace(/!\[([^\]]*)\]\(((?:https:\/\/|\/)[^\s)]+)\)/g, (m, alt, url) => `<img src="${url}" alt="${alt}" loading="lazy">`);
  s = s.replace(/\[([^\]]+)\]\(((?:https?:\/\/|\/|mailto:|#)[^\s)]+)\)/g, (m, txt, url) => {
    const ext = /^https?:\/\//.test(url) && !url.startsWith(HOST) ? ' target="_blank" rel="noopener"' : "";
    return `<a href="${url}"${ext}>${txt}</a>`;
  });
  s = s.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>").replace(/(^|[^*])\*([^*\s][^*]*)\*/g, "$1<em>$2</em>");
  return s;
}
function markdown(src) {
  const lines = esc(String(src || "").replace(/\r\n?/g, "\n")).split("\n");
  const out = [];
  let i = 0;
  while (i < lines.length) {
    const l = lines[i];
    if (/^```/.test(l)) {
      const code = [];
      i++;
      while (i < lines.length && !/^```/.test(lines[i])) code.push(lines[i++]);
      i++;
      out.push(`<pre><code>${code.join("\n")}</code></pre>`);
      continue;
    }
    let m = l.match(/^(#{1,3})\s+(.*)$/);
    if (m) { const n = m[1].length + 1; out.push(`<h${n}>${inline(m[2])}</h${n}>`); i++; continue; }
    if (/^\s*[-*]\s+/.test(l)) {
      const items = [];
      while (i < lines.length && /^\s*[-*]\s+/.test(lines[i])) items.push(`<li>${inline(lines[i++].replace(/^\s*[-*]\s+/, ""))}</li>`);
      out.push(`<ul>${items.join("")}</ul>`);
      continue;
    }
    if (/^\s*\d+[.)]\s+/.test(l)) {
      const items = [];
      while (i < lines.length && /^\s*\d+[.)]\s+/.test(lines[i])) items.push(`<li>${inline(lines[i++].replace(/^\s*\d+[.)]\s+/, ""))}</li>`);
      out.push(`<ol>${items.join("")}</ol>`);
      continue;
    }
    if (/^&gt;\s?/.test(l)) {
      const q = [];
      while (i < lines.length && /^&gt;\s?/.test(lines[i])) q.push(inline(lines[i++].replace(/^&gt;\s?/, "")));
      out.push(`<blockquote><p>${q.join("<br>")}</p></blockquote>`);
      continue;
    }
    if (/^---+\s*$/.test(l)) { out.push("<hr>"); i++; continue; }
    if (!l.trim()) { i++; continue; }
    const para = [];
    while (i < lines.length && lines[i].trim() && !/^(#{1,3}\s|```|\s*[-*]\s+|\s*\d+[.)]\s+|&gt;|---+\s*$)/.test(lines[i])) para.push(inline(lines[i++]));
    const only = para.length === 1 && /^<img [^>]+>$/.test(para[0]);
    out.push(only ? `<figure>${para[0]}</figure>` : `<p>${para.join("<br>")}</p>`);
  }
  return out.join("\n");
}
function bodyHTML(post) {
  const one = (text) => (post.format === "html" ? String(text || "") : markdown(text));
  if (post.body_ms && post.body_ms.trim()) return `<div lang="en">${one(post.body_en)}</div><div lang="ms">${one(post.body_ms)}</div>`;
  return one(post.body_en);
}
function both(en, ms) { return ms && ms.trim() && ms.trim() !== en.trim() ? t(esc(en), esc(ms)) : esc(en); }

// ---- the page frame --------------------------------------------------------------------------------
const FALLBACK_SHELL = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>@@TITLE@@ — Choutes Project</title><meta name="description" content="@@DESC@@"><link rel="canonical" href="https://blog.choutes.com/@@PATH@@">
<link rel="stylesheet" href="/assets/css/site.css"><link rel="icon" href="/assets/img/icon.svg" type="image/svg+xml"></head>
<body><header class="site-header"><div class="wrap bar"><a class="brand" href="https://choutes.com/"><img class="logo-dark" src="/assets/img/logo-white.png" width="129" height="44" alt="Choutes Project"><img class="logo-light" src="/assets/img/logo-dark.png" width="129" height="44" alt="Choutes Project"></a></div></header>
<main id="main">@@BODY@@</main><script src="/assets/js/site.js" defer></script></body></html>`;

async function shell(ctx) {
  const key = new Request(`${HOST}/_cache/${V}/shell`);
  const hit = await caches.default.match(key);
  if (hit) return hit.text();
  let text = FALLBACK_SHELL;
  try {
    const r = await fetch(`${SITE}/blog-shell.html`, { cf: { cacheTtl: 300 } });
    if (r.ok) {
      const s = await r.text();
      if (s.includes("@@BODY@@")) text = s;
    }
  } catch (e) { /* the fallback frame */ }
  ctx.waitUntil(caches.default.put(key, new Response(text, { headers: { "cache-control": "public, max-age=300" } })));
  return text;
}

// Content Security Policy: only this site, the pictures of choutes.com, and Turnstile; inline scripts of
// the frame are allowed by their hash.
async function csp(html) {
  const hashes = [];
  const re = /<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/g;
  let m;
  while ((m = re.exec(html))) {
    const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(m[1]));
    hashes.push(`'sha256-${btoa(String.fromCharCode(...new Uint8Array(d)))}'`);
  }
  return [`default-src 'self'`, `script-src 'self' https://choutes.com https://challenges.cloudflare.com ${hashes.join(" ")}`, `style-src 'self' 'unsafe-inline'`,
    `img-src 'self' data: https://choutes.com`, `font-src 'self'`, `connect-src 'self'`, `frame-src https://challenges.cloudflare.com`,
    `form-action 'self'`, `base-uri 'self'`, `object-src 'none'`, `frame-ancestors 'self'`, `worker-src 'none'`, `manifest-src 'self'`, `upgrade-insecure-requests`].join("; ");
}

async function page(ctx, { title, titleMs, desc, path, body, status, noindex, image }) {
  let s = await shell(ctx);
  const ttl = esc(title), ttlMs = esc(titleMs || title);
  s = s.split("@@TITLE_MS@@").join(ttlMs).split("@@TITLE@@").join(ttl).split("@@DESC@@").join(esc(desc || ""))
       .split("@@PATH@@").join(esc(path || ""));
  if (image) s = s.replace(/https:\/\/choutes\.com\/assets\/img\/og-image\.jpg/g, image.startsWith("/") ? HOST + image : image);
  if (noindex && !s.includes('name="robots"')) s = s.replace("</head>", '<meta name="robots" content="noindex">\n</head>');
  s = s.replace("</head>", `<link rel="stylesheet" href="/static/blog.css?v=${V}">\n<link rel="alternate" type="application/rss+xml" title="Choutes Project News &amp; Updates" href="/feed.xml">\n</head>`);
  // The loading screen comes from choutes.com itself, so its pictures are the ones the browser has already.
  s = s.replace('src="/assets/js/splash.js', 'src="https://choutes.com/assets/js/splash.js');
  // The account button in the header (filled in by blog.js: a picture and a menu when signed in).
  s = s.replace('<button class="icon-btn menu-toggle"', `<div class="bl-acct" data-bl-acct><a class="icon-btn bl-acct-guest" href="/account" aria-label="Sign in" title="Sign in">${ICON_USER}</a></div><button class="icon-btn menu-toggle"`);
  s = s.replace("@@BODY@@", body);
  return new Response(s, { status: status || 200, headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-cache",
    "content-security-policy": await csp(s), ...SECURITY } });
}

function head(eyebrowEn, eyebrowMs, h1, lead) {
  return `<section class="page-head bl-head"><div class="wrap"><span class="eyebrow">${t(eyebrowEn, eyebrowMs)}</span><h1>${h1}</h1>${lead ? `<p class="lead">${lead}</p>` : ""}</div></section>`;
}

function today() {
  const d = new Date();
  const o = { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "Asia/Kuala_Lumpur" };
  return t3(esc(d.toLocaleDateString("en-GB", o)), esc(d.toLocaleDateString("ms-MY", o)), esc(d.toLocaleDateString("zh-CN", o)));
}
function masthead(q, small) {
  return `<section class="bl-mast${small ? " small" : ""}"><div class="wrap">
    <div class="bl-mast-top"><span>${today()}</span><span class="bl-mast-links"><a href="/feed.xml">RSS</a></span></div>
    <a class="bl-mast-title" href="/"><span>Choutes Project</span> <b>${t("News", "Berita")}</b></a>
    <div class="bl-mast-bar"><span class="bl-mast-sub">${t("New versions, updates, and what is coming", "Versi baharu, kemas kini, dan apa yang akan datang")}</span>
    <form class="bl-search" action="/" role="search"><input type="search" name="q" value="${esc(q || "")}" placeholder="Search the news" data-placeholder-en="Search the news" data-placeholder-ms="Cari berita" aria-label="Search the news"><button class="btn btn-light btn-small" type="submit">${t("Search", "Cari")}</button></form></div>
  </div></section>`;
}

const SIDE = `<aside class="bl-side">
  <div class="bl-box"><h2>${t("Report a problem", "Laporkan masalah")}</h2>
    <p>${t("The fastest way is the #bug-reports channel on Discord. GitHub issues work too.", "Cara paling pantas ialah saluran #bug-reports di Discord. Isu GitHub juga boleh digunakan.")}</p>
    <div class="bl-links"><a class="btn btn-light btn-small" href="${DISCORD}" target="_blank" rel="noopener">Discord</a>
    <a class="btn btn-glass btn-small" href="https://github.com/Choutes-Project/Choutes-Project/issues/new?template=bug_report.yml" target="_blank" rel="noopener">GitHub</a></div></div>
  <div class="bl-box bl-box-review"><h2>${t("Rate Choutes Project", "Nilai Choutes Project")}</h2>
    <div class="bl-stars" aria-hidden="true">${'<svg viewBox="0 0 24 24"><path d="M12 2.8l2.8 5.8 6.4.9-4.6 4.5 1.1 6.3L12 17.3l-5.7 3 1.1-6.3-4.6-4.5 6.4-.9z"/></svg>'.repeat(5)}</div>
    <p>${t("Tried it? A review on SourceForge takes a minute and helps other people find Choutes Project.", "Sudah mencuba? Ulasan di SourceForge hanya seminit dan membantu orang lain menemui Choutes Project.")}</p>
    <a class="btn btn-light btn-small" href="https://sourceforge.net/projects/choutes-project/reviews/" target="_blank" rel="noopener">${t("Write a review", "Tulis ulasan")}</a></div>
  <div class="bl-box"><h2>${t("Your account", "Akaun anda")}</h2>
    <p>${t("Sign in to comment and to have your own profile. Liking and disliking works without an account. A username and a password are enough; an e-mail address is optional.", "Log masuk untuk mengulas dan mempunyai profil sendiri. Suka dan tidak suka boleh tanpa akaun. Nama pengguna dan kata laluan sudah cukup; alamat e-mel adalah pilihan.")}</p>
    <a class="btn btn-glass btn-small" href="/account" data-bl-account>${t("Sign in or create an account", "Log masuk atau buat akaun")}</a></div>
  <div class="bl-box"><h2>${t("Download", "Muat turun")}</h2>
    <p>${t("The newest version of Choutes Project.", "Versi terbaharu Choutes Project.")}</p>
    <a class="btn btn-glass btn-small" href="${SITE}/download.html">${t("Download Choutes Project", "Muat turun Choutes Project")}</a></div>
</aside>`;

// Likes and dislikes: of accounts (reactions) and of readers without an account (anon_reactions).
const RX = (kind, id, v) => `((SELECT COUNT(*) FROM reactions WHERE kind='${kind}' AND target_id=${id} AND value=${v}) + (SELECT COUNT(*) FROM anon_reactions WHERE kind='${kind}' AND target_id=${id} AND value=${v}))`;
const COUNTS = `${RX("post", "p.id", 1)} AS likes,
  ${RX("post", "p.id", -1)} AS dislikes,
  (SELECT COUNT(*) FROM comments c WHERE c.post_id=p.id AND c.deleted=0) AS comments`;
// A post without a picture gets a cover of its own: the Choutes Project mark, and the version in its title.
function cover(p, cls) {
  if (p.cover) return `<a class="${cls}" href="/p/${esc(p.slug)}" tabindex="-1" aria-hidden="true"><img src="${esc(p.cover)}" alt="" loading="lazy"></a>`;
  const ver = (String(p.title_en || "").match(/\d{4}\.\d{2}\.\d{2}/) || String(p.slug || "").match(/\d{4}\.\d{2}\.\d{2}/) || [""])[0];
  return `<a class="${cls} bl-ph bl-ph-${(p.id || 0) % 4}" href="/p/${esc(p.slug)}" tabindex="-1" aria-hidden="true"><span class="bl-ph-in"><img src="/assets/img/icon.svg" alt="" width="44" height="44">
    <span><b>Choutes Project</b>${ver ? `<em>${esc(ver)}</em>` : `<em>${t("News", "Berita")}</em>`}</span></span></a>`;
}
const I_UP = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 11v9H4v-9zM7 11l4-8a2 2 0 012 2v4h5.5a2 2 0 012 2.3l-1.2 7A2 2 0 0117.3 20H7"/></svg>';
const I_CHAT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/></svg>';
function stats(p) {
  return `<span class="bl-stats"><span title="Likes">${I_UP}${p.likes || 0}</span><span title="Comments">${I_CHAT}${p.comments || 0}</span></span>`;
}
function lead(p) {
  return `<article class="bl-lead">${cover(p, "bl-lead-img")}<div class="bl-lead-text"><span class="bl-kicker">${t("Latest", "Terkini")} · ${ago(p.created_at)}</span>
    <h2><a href="/p/${esc(p.slug)}">${both(p.title_en, p.title_ms)}</a></h2>${p.summary_en ? `<p>${both(p.summary_en, p.summary_ms)}</p>` : ""}
    <div class="bl-meta"><a class="bl-more" href="/p/${esc(p.slug)}">${t("Read the story", "Baca berita")} →</a>${stats(p)}</div></div></article>`;
}
function tile(p) {
  return `<article class="bl-tile">${cover(p, "bl-tile-img")}<span class="bl-kicker">${ago(p.created_at)}</span>
    <h3><a href="/p/${esc(p.slug)}">${both(p.title_en, p.title_ms)}</a></h3>${p.summary_en ? `<p>${both(p.summary_en, p.summary_ms)}</p>` : ""}${stats(p)}</article>`;
}
function row(p) {
  return `<article class="bl-row"><span class="bl-kicker">${ago(p.created_at)}</span><div><h3><a href="/p/${esc(p.slug)}">${both(p.title_en, p.title_ms)}</a></h3>
    ${p.summary_en ? `<p>${both(p.summary_en, p.summary_ms)}</p>` : ""}</div>${cover(p, "bl-row-img")}</article>`;
}

async function listPage(request, env, ctx) {
  const url = new URL(request.url);
  const n = Math.max(1, parseInt(url.searchParams.get("page") || "1", 10) || 1);
  const q = (url.searchParams.get("q") || "").trim().slice(0, 60);
  const front = n === 1 && !q;
  const per = front ? 24 : 20;
  const offset = front ? 0 : 24 + (n - 2) * 20;
  const where = q ? "AND (title_en LIKE ?1 OR title_ms LIKE ?1 OR summary_en LIKE ?1 OR summary_ms LIKE ?1 OR body_en LIKE ?1 OR body_ms LIKE ?1)" : "";
  const rows = (await env.DB.prepare(`SELECT p.*, ${COUNTS} FROM posts p WHERE published=1 ${where} ORDER BY created_at DESC LIMIT ${per + 1} OFFSET ${q ? (n - 1) * 20 : Math.max(0, offset)}`)
    .bind(...(q ? [`%${q}%`] : [])).all()).results;
  const more = rows.length > per;
  const list = rows.slice(0, per);
  let main;
  if (!list.length) {
    main = `<p class="bl-empty">${q ? t("No post matches your search.", "Tiada hantaran sepadan dengan carian anda.") : t("No posts yet.", "Belum ada hantaran.")}</p>`;
  } else if (front) {
    const top = list.slice(1, 4), rest = list.slice(4);
    main = lead(list[0]) +
      (top.length ? `<h2 class="bl-section-title">${t("Top stories", "Berita utama")}</h2><div class="bl-tiles">${top.map(tile).join("")}</div>` : "") +
      (rest.length ? `<div class="bl-columns"><div><h2 class="bl-section-title">${t("More news", "Berita lain")}</h2><div class="bl-rows">${rest.map(row).join("")}</div></div>${SIDE}</div>` : `<div class="bl-columns"><div></div>${SIDE}</div>`);
  } else {
    main = `<div class="bl-columns"><div>${q ? `<h2 class="bl-section-title">${t("Search", "Carian")}: “${esc(q)}”</h2>` : `<h2 class="bl-section-title">${t("Older news", "Berita lama")}</h2>`}<div class="bl-rows">${list.map(row).join("")}</div></div>${SIDE}</div>`;
  }
  const qs = (k) => `?${q ? "q=" + encodeURIComponent(q) + "&" : ""}page=${k}`;
  const pager = (n > 1 || more) ? `<nav class="bl-pager">${n > 1 ? `<a class="btn btn-glass btn-small" href="${n === 2 && !q ? "/" : qs(n - 1)}">← ${t("Newer", "Lebih baharu")}</a>` : "<span></span>"}${more ? `<a class="btn btn-glass btn-small" href="${qs(n + 1)}">${t("Older", "Lebih lama")} →</a>` : ""}</nav>` : "";
  const body = masthead(q, false) + `<section class="section bl-section"><div class="wrap">${main}${pager}</div></section>
    <script src="/static/blog.js?v=${V}" defer></script>`;
  return page(ctx, { title: "News & Updates", titleMs: "Berita & Kemas Kini", desc: "News and updates of Choutes Project: new versions, the updates for installed computers, and what is coming.", path: n > 1 || q ? qs(n) : "", body });
}

function readingTime(html) {
  const words = String(html || "").replace(/<span lang="ms">[\s\S]*?<\/span>|<div lang="ms">[\s\S]*?<\/div>/g, "").replace(/<[^>]+>/g, " ").split(/\s+/).filter(Boolean).length;
  const m = Math.max(1, Math.round(words / 200));
  return t3(`${m} min read`, `${m} min bacaan`, `阅读约 ${m} 分钟`);
}

async function postPage(env, ctx, slug) {
  const p = await env.DB.prepare("SELECT * FROM posts WHERE slug=?1 AND published=1").bind(slug).first();
  if (!p) return notFound(ctx);
  const html = bodyHTML(p);
  const hero = p.cover && !html.includes(p.cover.replace(/\.webp$/, "")) ? `<figure class="bl-hero"><img src="${esc(p.cover)}" alt=""></figure>` : "";
  const others = (await env.DB.prepare(`SELECT p.*, ${COUNTS} FROM posts p WHERE published=1 AND id<>?1 ORDER BY created_at DESC LIMIT 3`).bind(p.id).all()).results;
  const newer = await env.DB.prepare("SELECT slug, title_en, title_ms FROM posts WHERE published=1 AND created_at>?1 ORDER BY created_at ASC LIMIT 1").bind(p.created_at).first();
  const older = await env.DB.prepare("SELECT slug, title_en, title_ms FROM posts WHERE published=1 AND created_at<?1 ORDER BY created_at DESC LIMIT 1").bind(p.created_at).first();
  const nav = (newer || older) ? `<nav class="bl-prevnext">${older ? `<a href="/p/${esc(older.slug)}"><small>← ${t("Older", "Lebih lama")}</small>${both(older.title_en, older.title_ms)}</a>` : "<span></span>"}${newer ? `<a class="next" href="/p/${esc(newer.slug)}"><small>${t("Newer", "Lebih baharu")} →</small>${both(newer.title_en, newer.title_ms)}</a>` : ""}</nav>` : "";
  const body = masthead("", true) + `<section class="section bl-section bl-post-section"><div class="wrap"><div class="bl-columns"><div class="bl-main">
    <article class="bl-post" data-post="${p.id}">
      <div class="bl-post-head"><span class="bl-kicker">${ago(p.created_at)} · ${readingTime(html)}${p.updated_at > p.created_at + DAY ? ` · ${t("updated", "dikemas kini")} ${ago(p.updated_at)}` : ""}</span>
      <h1>${both(p.title_en, p.title_ms)}</h1>${p.summary_en ? `<p class="bl-standfirst">${both(p.summary_en, p.summary_ms)}</p>` : ""}
      <div class="bl-byline"><img src="/assets/img/icon.svg" alt="" width="28" height="28"><span>Choutes Project</span><button type="button" class="bl-share" data-url="${HOST}/p/${esc(p.slug)}">${t("Copy link", "Salin pautan")}</button></div></div>
      ${hero}
      <div class="bl-body">${html}</div>
      <div class="bl-react" data-kind="post" data-id="${p.id}"></div>
    </article>
    ${nav}
    <section class="bl-comments" id="comments" data-post="${p.id}" data-slug="${esc(p.slug)}">
      <h2>${t("Comments", "Ulasan")}</h2><div class="bl-comment-form"></div><div class="bl-comment-list"><p class="bl-muted">${t("Loading the comments…", "Memuatkan ulasan…")}</p></div>
    </section></div>${SIDE}</div>
    ${others.length ? `<h2 class="bl-section-title">${t("More news", "Berita lain")}</h2><div class="bl-tiles">${others.map(tile).join("")}</div>` : ""}
    </div></section>
    <script src="/static/blog.js?v=${V}" defer></script>`;
  return page(ctx, { title: p.title_en, titleMs: p.title_ms || p.title_en, desc: p.summary_en || p.title_en, path: `p/${p.slug}`, body, image: p.cover });
}

const ICON_USER = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4 21a8 8 0 0116 0" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>';
const ICON = {
  chat: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/></svg>',
  thumb: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 11v9H4v-9zM7 11l4-8a2 2 0 012 2v4h5.5a2 2 0 012 2.3l-1.2 7A2 2 0 0117.3 20H7"/></svg>',
  user: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0116 0"/></svg>',
  mail: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18v12H3zM3 7l9 6 9-6"/><path d="M4 4l16 16"/></svg>',
  key: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3M15 8l2 2"/></svg>',
  clock: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
  heart: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20s-7-4.5-7-10a4 4 0 017-2.6A4 4 0 0119 10c0 5.5-7 10-7 10z"/></svg>',
  bug: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="7" y="7" width="10" height="13" rx="5"/><path d="M12 7V4M7 12H3M21 12h-4M7 17l-3 2M17 17l3 2M7 9L4 7M17 9l3-2"/></svg>',
  shield: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/></svg>',
  rss: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19h.01M5 11a8 8 0 018 8M5 4a15 15 0 0115 15"/></svg>',
};
const item = (icon, en, ms, den, dms) => `<li><span class="bl-ico">${ICON[icon]}</span><div><strong>${t(en, ms)}</strong><span>${t(den, dms)}</span></div></li>`;

async function accountPage(ctx, turnstileSite) {
  const body = masthead("", true) + `<section class="section bl-section bl-auth-section"><div class="wrap"><div class="bl-auth" id="bl-auth">
    <div id="bl-account" data-turnstile="${esc(turnstileSite || "")}"><div class="bl-card bl-loading"><span class="bl-spinner" aria-hidden="true"></span>${t("Loading…", "Memuatkan…")}</div></div>
    <aside class="bl-auth-side">
      <h2>${t("Your account for the news", "Akaun anda untuk berita")}</h2>
      <p class="bl-muted">${t("Reading needs no account. With one you can join in:", "Membaca tidak memerlukan akaun. Dengan akaun anda boleh turut serta:")}</p>
      <ul class="bl-feats">
        ${item("chat", "Comment on the posts", "Ulas hantaran", "Ask about an update, or tell what you see on your computer.", "Tanya tentang kemas kini, atau ceritakan apa yang anda lihat pada komputer anda.")}
        ${item("thumb", "Like or dislike", "Suka atau tidak suka", "Posts and comments, so the useful ones stand out.", "Hantaran dan ulasan, supaya yang berguna menonjol.")}
        ${item("user", "Your own name and picture", "Nama dan gambar anda sendiri", "Your own picture (at most 500 KB), or a colour that is only your account's.", "Gambar anda sendiri (paling besar 500 KB), atau warna yang hanya milik akaun anda.")}
      </ul>
      <h3>${t("Good to know", "Perlu tahu")}</h3>
      <ul class="bl-feats small">
        ${item("mail", "E-mail is optional", "E-mel adalah pilihan", "A username and a password are enough; with an e-mail address you can also sign in with it. No mail is ever sent: keep the recovery key, it is the only way back when you forget the password.", "Nama pengguna dan kata laluan sudah cukup; dengan alamat e-mel anda juga boleh log masuk dengannya. Tiada mel dihantar: simpan kunci pemulihan, itu satu-satunya cara masuk semula jika anda lupa kata laluan.")}
        ${item("clock", "30 days", "30 hari", "An account not used for 30 days is deleted by itself; its comments stay, as “Deleted account”.", "Akaun yang tidak digunakan selama 30 hari dipadam dengan sendirinya; ulasannya kekal, sebagai “Akaun dipadam”.")}
        ${item("heart", "Be kind", "Bersopan", "A rude comment is not posted and blocks comments for 7 days; again within a year, for a year.", "Ulasan kasar tidak dihantar dan menyekat ulasan selama 7 hari; berulang dalam setahun, selama setahun.")}
        ${item("bug", "Found a problem?", "Jumpa masalah?", `Reports are solved fastest in #bug-reports on <a href="${DISCORD}" target="_blank" rel="noopener">Discord</a>.`, `Laporan diselesaikan paling pantas di #bug-reports di <a href="${DISCORD}" target="_blank" rel="noopener">Discord</a>.`)}
        ${item("shield", "Your data", "Data anda", 'What is kept is in the <a href="https://choutes.com/privacy.html">Privacy Policy</a>. The IP address is seen only by the maintainer, against spam; no tracking, no advertising.', 'Apa yang disimpan ada dalam <a href="https://choutes.com/privacy.html">Dasar Privasi</a>. Alamat IP hanya dilihat oleh penyelenggara, untuk menghalang spam; tiada penjejakan, tiada iklan.')}
      </ul>
    </aside>
  </div></div></section>
    ${turnstileSite ? '<script src="https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit" async defer></script>' : ""}
    <script src="/static/blog.js?v=${V}" defer></script>`;
  return page(ctx, { title: "Account", titleMs: "Akaun", desc: "Sign in to the news of Choutes Project.", path: "account", body, noindex: true });
}

// The public profile of an account: name, picture, bio, gender (when given), and its latest comments.
async function profileData(env, username) {
  const u = await env.DB.prepare(`SELECT id, username, display_name, avatar, avatar_key, hue, bio, gender, created_at, country,
      (SELECT COUNT(*) FROM comments c WHERE c.user_id=users.id AND c.deleted=0) AS comments,
      (SELECT COUNT(*) FROM reactions r JOIN comments c ON r.kind='comment' AND r.target_id=c.id WHERE c.user_id=users.id AND c.deleted=0 AND r.value=1)
      + (SELECT COUNT(*) FROM anon_reactions a JOIN comments c ON a.kind='comment' AND a.target_id=c.id WHERE c.user_id=users.id AND c.deleted=0 AND a.value=1) AS likes
    FROM users WHERE username=?1`).bind(username).first();
  if (!u) return null;
  const recent = (await env.DB.prepare(`SELECT c.id, c.body, c.created_at, p.slug, p.title_en, p.title_ms FROM comments c JOIN posts p ON p.id=c.post_id
    WHERE c.user_id=?1 AND c.deleted=0 AND p.published=1 ORDER BY c.created_at DESC LIMIT 20`).bind(u.id).all()).results;
  return { user: { username: u.username, display_name: u.display_name || u.username, avatar: u.avatar, avatar_url: avatarURL(u), hue: u.hue == null ? hueOf(u.id) : u.hue, country: u.country || null, bio: u.bio || "",
    gender: u.gender || "", created_at: u.created_at, comments: u.comments, likes: u.likes }, comments: recent };
}
// No own picture: the mascot on a gradient of its own (the hue follows the golden angle of the account
// number, so accounts next to each other never get the same colour).
function hueOf(id) { return Math.round((id * 137.508) % 360); }
function avatarHTML(u, size) {
  const st = `width:${size}px;height:${size}px`;
  if (u.avatar_url) return `<span class="bl-av bl-av-own" style="${st}"><img src="${esc(u.avatar_url)}" alt=""></span>`;
  const pose = AVATAR_POSES.includes(String(u.avatar || "").split("-")[0]) ? String(u.avatar).split("-")[0] : "stand";
  return `<span class="bl-av bl-av-h" style="${st};--h:${parseInt(u.hue, 10) || 0}"><img src="/assets/img/mascot-${pose}.svg" alt=""></span>`;
}
const GENDER = { male: ["Male", "Lelaki"], female: ["Female", "Perempuan"] };
async function noUser(ctx, username) {
  return page(ctx, { title: "No such user", titleMs: "Pengguna tiada", desc: "This user does not exist.", path: `u/${username}`, status: 404, noindex: true,
    body: masthead("", true) + `<section class="section bl-section"><div class="wrap"><div class="bl-card bl-nouser">
      <span class="bl-av bl-av-gone" style="width:96px;height:96px"></span>
      <h1>${t("This user does not exist", "Pengguna ini tidak wujud")}</h1>
      <p class="bl-muted"><strong>@${esc(username)}</strong> ${t("was never made, or the account was deleted: by its owner, by the system after 30 days without use, or by the maintainer.",
        "tidak pernah dibuat, atau akaunnya telah dipadam: oleh pemiliknya, oleh sistem selepas 30 hari tidak digunakan, atau oleh penyelenggara.")}</p>
      <p class="bl-muted small">${t("Comments of deleted accounts stay, shown as “Deleted account”.", "Ulasan akaun yang dipadam kekal, ditunjukkan sebagai “Akaun dipadam”.")}</p>
      <div class="btn-row"><a class="btn btn-light btn-small" href="/">${t("See all news", "Lihat semua berita")}</a><a class="btn btn-glass btn-small" href="/account?mode=register">${t("Create an account", "Buat akaun")}</a></div>
    </div></div></section>` });
}
async function profilePage(env, ctx, username) {
  const d = await profileData(env, username);
  if (!d) return noUser(ctx, username);
  const u = d.user;
  const list = d.comments.length ? d.comments.map((c) => `<article class="bl-pc"><a class="bl-pc-post" href="/p/${esc(c.slug)}#c${c.id}">${both(c.title_en, c.title_ms)}</a>
      <p>${esc(c.body).replace(/\n/g, "<br>")}</p><span class="bl-muted">${ago(c.created_at)}</span></article>`).join("")
    : `<p class="bl-muted">${t("No comments yet.", "Belum ada ulasan.")}</p>`;
  const body = masthead("", true) + `<section class="section bl-section"><div class="wrap"><div class="bl-profile" data-profile="${esc(u.username)}">
    <div class="bl-card bl-profile-card">${avatarHTML(u, 112)}
      <h1>${esc(u.display_name)}</h1><span class="bl-muted">@${esc(u.username)}</span>
      ${u.gender ? `<span class="bl-gender bl-gender-${u.gender}">${t(...GENDER[u.gender])}</span>` : ""}
      ${u.bio ? `<p class="bl-bio">${esc(u.bio).replace(/\n/g, "<br>")}</p>` : ""}
      <div class="bl-pstats"><div><b>${u.comments}</b><span>${t("comments", "ulasan")}</span></div><div><b>${u.likes}</b><span>${t("likes received", "suka diterima")}</span></div>
        <div><b>${(() => { const d = new Date(u.created_at * 1000), o = { day: "numeric", month: "short", year: "numeric", timeZone: "Asia/Kuala_Lumpur" }; return t3(esc(d.toLocaleDateString("en-GB", o)), esc(d.toLocaleDateString("ms-MY", o)), esc(d.toLocaleDateString("zh-CN", o))); })()}</b><span>${t("member since", "ahli sejak")}</span></div></div>
      <a class="btn btn-glass btn-small bl-own-only" href="/account" hidden>${t("Edit my profile", "Sunting profil saya")}</a>
    </div>
    <div class="bl-profile-main"><h2 class="bl-section-title">${t("Latest comments", "Ulasan terkini")}</h2><div class="bl-pcs">${list}</div></div>
  </div></div></section><script src="/static/blog.js?v=${V}" defer></script>`;
  return page(ctx, { title: `${u.display_name} (@${u.username})`, desc: `The profile of @${u.username} on the news of Choutes Project.`, path: `u/${u.username}`, body, noindex: true });
}

async function adminPage(ctx) {
  const body = head("Admin", "Admin", "News &amp; Updates: admin", "") +
    `<section class="section bl-section"><div class="wrap"><div id="bl-admin"><p class="bl-muted">Loading…</p></div></div></section>
    <script src="/static/admin.js?v=${V}" defer></script>`;
  return page(ctx, { title: "Admin", desc: "", path: "admin", body, noindex: true });
}

async function notFound(ctx) {
  return page(ctx, { title: "Page not found", titleMs: "Halaman tidak ditemui", desc: "This page does not exist.", path: "", status: 404, noindex: true,
    body: masthead("", true) + head("News &amp; Updates", "Berita &amp; Kemas Kini", t("Page not found", "Halaman tidak ditemui"),
      t('This page does not exist. <a href="/">See all news</a>.', 'Halaman ini tidak wujud. <a href="/">Lihat semua berita</a>.')) });
}

// The feed: XML for feed readers; a browser that opens the address gets a page that explains it.
async function feed(request, env, ctx) {
  const rows = (await env.DB.prepare("SELECT * FROM posts WHERE published=1 ORDER BY created_at DESC LIMIT 20").all()).results;
  const browser = request.headers.get("sec-fetch-dest") === "document" && !new URL(request.url).searchParams.has("xml");
  if (browser) {
    const list = rows.map(row).join("");
    const body = masthead("", true) + `<section class="section bl-section"><div class="wrap"><div class="bl-columns"><div>
      <div class="bl-feed-head"><span class="bl-ico big">${ICON.rss}</span><div><h1>${t("Follow the news", "Ikuti berita")}</h1>
      <p class="bl-muted">${t("This is the RSS feed of the news of Choutes Project. Add its address to a feed reader app, and every new post appears there by itself. No account and no e-mail are needed.",
        "Ini suapan RSS berita Choutes Project. Tambah alamatnya ke aplikasi pembaca suapan, dan setiap hantaran baharu muncul di sana dengan sendirinya. Tiada akaun dan tiada e-mel diperlukan.")}</p></div></div>
      <div class="bl-feed-url"><code>${HOST}/feed.xml</code><button type="button" class="btn btn-light btn-small bl-share" data-url="${HOST}/feed.xml">${t("Copy the address", "Salin alamat")}</button>
      <a class="btn btn-glass btn-small" href="/feed.xml?xml">${t("View the XML", "Lihat XML")}</a></div>
      <h2 class="bl-section-title">${t("In the feed now", "Dalam suapan sekarang")}</h2><div class="bl-rows">${list}</div></div>${SIDE}</div></div></section>
      <script src="/static/blog.js?v=${V}" defer></script>`;
    return page(ctx, { title: "RSS feed", titleMs: "Suapan RSS", desc: "The RSS feed of the news of Choutes Project.", path: "feed.xml", body, noindex: true });
  }
  const items = rows.map((p) => `
  <item>
    <title>${esc(p.title_en)}</title>
    <link>${HOST}/p/${esc(p.slug)}</link>
    <guid isPermaLink="true">${HOST}/p/${esc(p.slug)}</guid>
    <pubDate>${new Date(p.created_at * 1000).toUTCString()}</pubDate>
    <description>${esc(p.summary_en || "")}</description>${p.cover ? `
    <enclosure url="${esc(p.cover.startsWith("/assets/") ? SITE + p.cover : p.cover.startsWith("/") ? HOST + p.cover : p.cover)}" type="image/${p.cover.endsWith(".png") ? "png" : p.cover.endsWith(".jpg") ? "jpeg" : "webp"}" length="0"/>` : ""}
  </item>`).join("");
  const last = rows.length ? new Date(Math.max(...rows.map((p) => p.updated_at || p.created_at)) * 1000).toUTCString() : new Date().toUTCString();
  return new Response(`<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>Choutes Project News &amp; Updates</title>
  <link>${HOST}/</link>
  <atom:link href="${HOST}/feed.xml" rel="self" type="application/rss+xml"/>
  <description>New versions, updates, and what is coming for Choutes Project.</description>
  <language>en</language>
  <lastBuildDate>${last}</lastBuildDate>
  <image><url>${SITE}/assets/img/apple-touch-icon.png</url><title>Choutes Project News &amp; Updates</title><link>${HOST}/</link></image>${items}
</channel>
</rss>
`, { headers: { "content-type": "application/rss+xml; charset=utf-8", "cache-control": "public, max-age=300", "vary": "sec-fetch-dest", "x-content-type-options": "nosniff" } });
}

// ---- accounts ----------------------------------------------------------------------------------------
const tokenHash = (env, username, token) => sha256(`${env.PEPPER}:${username}:${normToken(token)}`);
const PBKDF2_ROUNDS = 12000;
function hex(bytes) { return [...new Uint8Array(bytes)].map((b) => b.toString(16).padStart(2, "0")).join(""); }
function unhex(s) { return new Uint8Array((String(s).match(/../g) || []).map((h) => parseInt(h, 16))); }
async function passwordHash(env, password, saltHex) {
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(String(password).normalize("NFKC")), "PBKDF2", false, ["deriveBits"]);
  const salt = new Uint8Array([...unhex(saltHex), ...new TextEncoder().encode(env.PEPPER || "")]);
  return hex(await crypto.subtle.deriveBits({ name: "PBKDF2", hash: "SHA-256", salt, iterations: PBKDF2_ROUNDS }, key, 256));
}
function same(a, b) {
  a = String(a || ""); b = String(b || "");
  if (a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}
const COMMON = new Set(["password", "password1", "password123", "12345678", "123456789", "1234567890", "11111111", "00000000", "qwerty123", "qwertyuiop", "iloveyou", "choutes123", "choutesproject", "abcd1234", "admin123", "letmein123", "88888888", "asdfghjkl"]);
const MIN_PW = 10;
async function pwned(pw) {
  try {
    const d = await crypto.subtle.digest("SHA-1", new TextEncoder().encode(pw));
    const h = [...new Uint8Array(d)].map((b) => b.toString(16).padStart(2, "0")).join("").toUpperCase();
    const r = await fetch(`https://api.pwnedpasswords.com/range/${h.slice(0, 5)}`, { headers: { "add-padding": "true", "user-agent": "blog.choutes.com" }, signal: AbortSignal.timeout(3000) });
    if (!r.ok) return false;
    const rest = h.slice(5);
    return (await r.text()).split("\n").some((l) => { const [suf, n] = l.trim().split(":"); return suf === rest && parseInt(n, 10) > 0; });
  } catch (e) { return false; }   // the check never stops someone from signing up
}
async function passwordProblem(username, pw) {
  pw = String(pw || "");
  if (pw.length < MIN_PW) return [`A password has at least ${MIN_PW} characters.`, `Kata laluan mempunyai sekurang-kurangnya ${MIN_PW} aksara.`];
  if (pw.length > 128) return ["A password has at most 128 characters.", "Kata laluan mempunyai paling banyak 128 aksara."];
  if (COMMON.has(pw.toLowerCase()) || pw.toLowerCase().includes(username) || /^(.)\1+$/.test(pw)) return ["This password is too easy to guess.", "Kata laluan ini terlalu mudah diteka."];
  if (await pwned(pw)) return ["This password appeared in a data breach of another website, so it is not safe. Choose another one.", "Kata laluan ini pernah bocor dalam kebocoran data laman web lain, jadi ia tidak selamat. Pilih yang lain."];
  return null;
}
function cookieValue(request, name) {
  const m = (request.headers.get("cookie") || "").match(new RegExp("(?:^|; )" + name + "=([^;]*)"));
  return m ? m[1] : null;
}
async function log(env, userId, kind, detail) {
  try { await env.DB.prepare("INSERT INTO events (user_id, kind, detail, at) VALUES (?1, ?2, ?3, ?4)").bind(userId, kind, detail == null ? null : String(detail).slice(0, 300), now()).run(); } catch (e) { /* the log never stops a request */ }
}
async function currentUser(request, env) {
  const raw = cookieValue(request, SESSION) || cookieValue(request, "cb_session");
  if (!raw) return null;
  const u = await env.DB.prepare("SELECT u.* FROM sessions s JOIN users u ON u.id=s.user_id WHERE s.hash=?1 AND s.expires>?2").bind(await sha256(raw), now()).first();
  const ip = ipOf(request), cc = countryOf(request);
  if (u && (now() - (u.last_seen || 0) > 3600 || (ip && ip !== u.ip))) {
    await env.DB.prepare("UPDATE users SET last_seen=?1, ip=COALESCE(?2, ip), country=COALESCE(?3, country) WHERE id=?4").bind(now(), ip, cc, u.id).run();
    u.last_seen = now(); if (ip) u.ip = ip; if (cc) u.country = cc;
  }
  return u || null;
}
function avatarURL(u) { return u && u.avatar_key ? `/${u.avatar_key}` : null; }
function publicUser(u) {
  if (!u) return null;
  return { id: u.id, username: u.username, display_name: u.display_name || u.username, avatar: u.avatar, avatar_url: avatarURL(u),
           hue: u.hue == null ? hueOf(u.id) : u.hue, email: u.email || "", bio: u.bio || "", gender: u.gender || "",
           has_password: !!u.pass_hash, blocked_until: u.blocked_until > now() ? u.blocked_until : 0, created_at: u.created_at };
}
async function startSession(env, userId) {
  const raw = b64url(randomBytes(32));
  await env.DB.prepare("INSERT INTO sessions (hash, user_id, expires) VALUES (?1, ?2, ?3)").bind(await sha256(raw), userId, now() + 30 * DAY).run();
  await env.DB.prepare("UPDATE users SET last_seen=?1 WHERE id=?2").bind(now(), userId).run();
  return { cookie: `${SESSION}=${raw}; Path=/; Max-Age=${30 * DAY}; HttpOnly; Secure; SameSite=Strict`, hash: await sha256(raw) };
}
const NO_COOKIE = `${SESSION}=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Strict`;
async function turnstileOK(env, token, request, action) {
  if (!env.TURNSTILE_SECRET) return true;
  if (!token || typeof token !== "string" || token.length > 2048) return false;
  const key = crypto.randomUUID();
  for (let attempt = 0; attempt < 2; attempt++) {
    try {
      const form = new FormData();
      form.append("secret", env.TURNSTILE_SECRET);
      form.append("response", token);
      form.append("idempotency_key", key);
      const ip = request.headers.get("cf-connecting-ip");
      if (ip) form.append("remoteip", ip);
      const r = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", { method: "POST", body: form, signal: AbortSignal.timeout(5000) });
      const d = await r.json();
      if ((d["error-codes"] || []).includes("internal-error") && attempt === 0) continue;
      return !!d.success && d.hostname === "blog.choutes.com" && (!action || d.action === action);
    } catch (e) { if (attempt === 1) return false; }
  }
  return false;
}
// Limits per connection (the bindings RL_AUTH and RL keep nothing): sign-in forms; comments and likes.
async function limited(env, request, what) {
  const rl = what === "auth" ? env.RL_AUTH : env.RL;
  if (!rl) return false;
  const { success } = await rl.limit({ key: what + ":" + (request.headers.get("cf-connecting-ip") || "-") });
  return !success;
}
const USERNAME = /^[a-z0-9_]{3,20}$/;
const RESERVED = new Set(["admin", "administrator", "choutes", "choutesproject", "choutes_project", "moderator", "mod", "staff", "official", "support", "root", "system", "deleted"]);

// A rude text: the user may not comment for 7 days, or for a year when it happens again within a year.
async function strike(env, u, what) {
  const t0 = now();
  const repeat = u.strikes > 0 && t0 - u.last_strike < 365 * DAY;
  const until = t0 + (repeat ? 365 : 7) * DAY;
  await env.DB.prepare("UPDATE users SET strikes=strikes+1, last_strike=?1, blocked_until=MAX(blocked_until, ?2) WHERE id=?3").bind(t0, until, u.id).run();
  await log(env, u.id, "rude", `${what}; blocked until ${new Date(until * 1000).toISOString().slice(0, 10)}`);
  return until;
}
function blockedFail(until) {
  const d = new Date(until * 1000).toISOString().slice(0, 10);
  return fail(403, `You cannot comment until ${d}.`, `Anda tidak boleh mengulas sehingga ${d}.`, { blocked_until: until });
}

// Deletes an account. Its comments stay (user 0: shown as “Deleted account”) unless removeComments; its likes and
// dislikes keep counting, under a number that no other account can get.
async function deleteUser(env, id, removeComments) {
  const u = await env.DB.prepare("SELECT avatar_key FROM users WHERE id=?1").bind(id).first();
  if (!u) return false;
  await env.DB.batch([
    removeComments ? env.DB.prepare("UPDATE comments SET deleted=1, user_id=0 WHERE user_id=?1").bind(id)
                   : env.DB.prepare("UPDATE comments SET user_id=0 WHERE user_id=?1").bind(id),
    env.DB.prepare("UPDATE OR IGNORE reactions SET user_id=-user_id-1000000000 WHERE user_id=?1").bind(id),
    env.DB.prepare("DELETE FROM reactions WHERE user_id=?1").bind(id),
    env.DB.prepare("DELETE FROM sessions WHERE user_id=?1").bind(id),
    env.DB.prepare("DELETE FROM events WHERE user_id=?1").bind(id),
    env.DB.prepare("UPDATE reports SET reporter_id=NULL WHERE reporter_id=?1").bind(id),
    removeComments ? env.DB.prepare("UPDATE reports SET status='closed' WHERE status='open' AND comment_id IN (SELECT id FROM comments WHERE deleted=1)") : env.DB.prepare("SELECT 1"),
    env.DB.prepare("DELETE FROM users WHERE id=?1").bind(id),
  ]);
  if (u.avatar_key) await env.IMG.delete(u.avatar_key).catch(() => {});
  return true;
}

async function anonId(request, env) {
  const raw = cookieValue(request, ANON);
  return raw && /^[A-Za-z0-9_-]{32}$/.test(raw) ? sha256(`${env.PEPPER}:anon:${raw}`) : null;
}
function signedIn(u) { return u ? null : fail(401, "Sign in first.", "Log masuk dahulu."); }
function ipOf(request) { return (request.headers.get("cf-connecting-ip") || "").slice(0, 45) || null; }
function countryOf(request) { const c = request.cf && request.cf.country; return /^[A-Z]{2}$/.test(c || "") && c !== "XX" && c !== "T1" ? c : null; }
// A keyed hash of the IP address (the address itself is not kept for likes and sign-up limits).
async function ipKey(env, request) { const ip = ipOf(request); return ip ? sha256(`${env.PEPPER}:ip:${ip}`) : null; }
const EMAIL = /^[^\s@<>()",;:]{1,64}@[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,24}$/;
function emailOf(v) { const e = String(v || "").trim().toLowerCase(); return e.length <= 120 && EMAIL.test(e) ? e : null; }
const SIGNUP_GAP = 21 * DAY;

async function api(request, env, ctx, path) {
  const method = request.method;
  if (method !== "GET" && !sameOrigin(request)) return fail(403, "Not allowed.", "Tidak dibenarkan.");
  if (path === "avatar" && method === "POST") return avatarUpload(request, env);
  if (method === "POST" && parseInt(request.headers.get("content-length") || "0", 10) > 32 * 1024) return fail(413, "The request is too large.", "Permintaan terlalu besar.");
  if (method === "POST" && !path.startsWith("admin/") && !/^application\/json\b/.test(request.headers.get("content-type") || "")) return fail(415, "Not allowed.", "Tidak dibenarkan.");
  const limits = { login: "auth", register: "auth", recover: "auth", password: "auth", "recovery-key": "auth", "account/delete": "auth", react: "react" };
  if (method === "POST" && limits[path] && await limited(env, request, limits[path])) return fail(429, "Too many tries from this connection. Wait a minute.", "Terlalu banyak cubaan dari sambungan ini. Tunggu seminit.");
  if (method === "POST" && /^posts\/\d+\/comments$/.test(path) && await limited(env, request, "comment")) return fail(429, "Too many comments from this connection. Wait a minute.", "Terlalu banyak ulasan dari sambungan ini. Tunggu seminit.");
  const body = method === "POST" ? await request.json().catch(() => ({})) : {};
  if (!body || typeof body !== "object" || Array.isArray(body)) return fail(400, "Not allowed.", "Tidak dibenarkan.");
  let m;

  // The latest posts, for the home page of choutes.com.
  if (path === "posts" && method === "GET") {
    const n = Math.max(1, Math.min(6, parseInt(new URL(request.url).searchParams.get("limit") || "3", 10) || 3));
    const rows = (await env.DB.prepare(`SELECT slug, title_en, title_ms, summary_en, summary_ms, cover, created_at FROM posts WHERE published=1 ORDER BY created_at DESC LIMIT ${n}`).all()).results;
    return json({ posts: rows }, 200, { "cache-control": "public, max-age=60", "access-control-allow-origin": "*" });
  }

  if (path === "me") return json({ user: publicUser(await currentUser(request, env)), avatars: { poses: AVATAR_POSES, colours: AVATAR_COLOURS } });

  if (path === "register" && method === "POST") {
    const username = String(body.username || "").trim().toLowerCase();
    if (!USERNAME.test(username)) return fail(400, "A username has 3 to 20 letters, digits, or _.", "Nama pengguna mempunyai 3 hingga 20 huruf, digit atau _.");
    if (RESERVED.has(username) || rude(username)) return fail(400, "This username cannot be used.", "Nama pengguna ini tidak boleh digunakan.");
    const bad = await passwordProblem(username, body.password);
    if (bad) return fail(400, ...bad);
    if (body.agree !== true || body.age !== true)
      return fail(400, "To create an account, agree to the Terms of Use and the Privacy Policy, and confirm that you are at least 13 years old.",
        "Untuk membuat akaun, bersetuju dengan Terma Penggunaan dan Dasar Privasi, dan sahkan bahawa anda berumur sekurang-kurangnya 13 tahun.");
    const email = body.email ? emailOf(body.email) : null;
    if (body.email && String(body.email).trim() && !email) return fail(400, "This e-mail address is not valid. It is optional: leave it empty if you like.", "Alamat e-mel ini tidak sah. Ia pilihan: biarkan kosong jika mahu.");
    // One account per connection in 3 weeks. Deleting an account frees the connection again, but two
    // deletions in 3 weeks block sign-ups from it for a week after the last one.
    if (!(await turnstileOK(env, body.turnstile, request, "register"))) return fail(400, "The check that you are a person did not pass. Try again.", "Semakan bahawa anda manusia tidak lulus. Cuba lagi.");
    const exists = await env.DB.prepare("SELECT id FROM users WHERE username=?1").bind(username).first();
    if (exists) return fail(409, "This username is taken.", "Nama pengguna ini sudah diambil.");
    if (email && await env.DB.prepare("SELECT id FROM users WHERE email=?1").bind(email).first()) return fail(409, "This e-mail address is used by another account.", "Alamat e-mel ini digunakan oleh akaun lain.");
    const ik = await ipKey(env, request), t0 = now();
    if (ik) {
      const sg = await env.DB.prepare("SELECT SUM(kind='register') AS r, SUM(kind='delete') AS d, MAX(CASE WHEN kind='delete' THEN at END) AS last_del, MIN(CASE WHEN kind='register' THEN at END) AS first_reg FROM signups WHERE ip_hash=?1 AND at>?2").bind(ik, t0 - SIGNUP_GAP).first();
      if ((sg.d || 0) >= 2 && t0 - sg.last_del < 7 * DAY) {
        const d = new Date((sg.last_del + 7 * DAY) * 1000).toISOString().slice(0, 10);
        return fail(429, `Accounts were made and deleted again and again from this connection. New accounts can be made from it again on ${d}.`, `Akaun dibuat dan dipadam berulang kali dari sambungan ini. Akaun baharu boleh dibuat darinya semula pada ${d}.`);
      }
      if ((sg.r || 0) - (sg.d || 0) >= 1) {
        const d = new Date(((sg.first_reg || t0) + SIGNUP_GAP) * 1000).toISOString().slice(0, 10);
        return fail(429, `An account was already made from this connection in the last 3 weeks. One account per person: sign in to it, or try again on ${d}.`, `Akaun sudah dibuat dari sambungan ini dalam 3 minggu lalu. Satu akaun seorang: log masuk ke akaun itu, atau cuba lagi pada ${d}.`);
      }
    }
    const key = newToken(), salt = hex(randomBytes(16));
    const avatar = `${AVATAR_POSES[Math.floor(Math.random() * AVATAR_POSES.length)]}-violet`;
    const ip = ipOf(request), cc = countryOf(request);
    const r = await env.DB.prepare("INSERT INTO users (username, token_hash, pass_hash, pass_salt, display_name, avatar, created_at, last_seen, terms_at, email, ip, country, reg_ip, reg_country) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?7, ?7, ?8, ?9, ?10, ?9, ?10)")
      .bind(username, await tokenHash(env, username, key), await passwordHash(env, body.password, salt), salt, username, avatar, t0, email, ip, cc).run();
    const id = r.meta.last_row_id;
    await env.DB.prepare("UPDATE users SET hue=?1 WHERE id=?2").bind(hueOf(id), id).run();
    if (ik) await env.DB.prepare("INSERT INTO signups (ip_hash, kind, at) VALUES (?1, 'register', ?2)").bind(ik, t0).run();
    await log(env, id, "register", `accepted the Terms of Use and the Privacy Policy of ${TERMS_DATE}; 13 or older${email ? "; with e-mail" : ""}; ${cc || "?"} ${ip || ""}`);
    const s = await startSession(env, id);
    return json({ username, recovery_key: key }, 200, { "set-cookie": s.cookie });
  }

  if (path === "login" && method === "POST") {
    const ident = String(body.username || "").trim().toLowerCase().slice(0, 120);
    const bad = () => fail(401, "The username, the e-mail address, or the password is not right. After 5 wrong tries, wait 15 minutes.", "Nama pengguna, alamat e-mel atau kata laluan tidak betul. Selepas 5 cubaan salah, tunggu 15 minit.");
    if (!(await turnstileOK(env, body.turnstile, request, "login"))) return fail(400, "The check that you are a person did not pass. Try again.", "Semakan bahawa anda manusia tidak lulus. Cuba lagi.");
    const u = await env.DB.prepare(ident.includes("@") ? "SELECT * FROM users WHERE email=?1" : "SELECT * FROM users WHERE username=?1").bind(ident).first();
    const username = u ? u.username : ident;
    // The same work when the account does not exist, so the answer time tells nothing.
    if (!u) { await passwordHash(env, body.password, "00000000000000000000000000000000"); return bad(); }
    const locked = u.fails >= 5 && now() - (u.last_fail || 0) < 900;
    // An account of the first weeks has no password yet: its token signs in once, then a password is set.
    const ok = u.pass_hash ? same(await passwordHash(env, body.password, u.pass_salt), u.pass_hash) : same(await tokenHash(env, username, body.password), u.token_hash);
    if (locked || !ok) {
      if (!locked) await env.DB.prepare("UPDATE users SET fails=CASE WHEN ?2-last_fail>900 THEN 1 ELSE fails+1 END, last_fail=?2 WHERE id=?1").bind(u.id, now()).run();
      await log(env, u.id, locked ? "login_locked" : "login_failed", null);
      return bad();
    }
    await env.DB.prepare("UPDATE users SET fails=0 WHERE id=?1").bind(u.id).run();
    await log(env, u.id, "login", null);
    const s = await startSession(env, u.id);
    return json({ user: publicUser(u) }, 200, { "set-cookie": s.cookie });
  }

  if (path === "recover" && method === "POST") {
    // The recovery key has 160 random bits: it cannot be guessed, so the waiting time of the sign-in does not
    // apply here (someone who knows only the username cannot lock its owner out of the recovery).
    const ident = String(body.username || "").trim().toLowerCase().slice(0, 120);
    const bad = () => fail(401, "The username, the e-mail address, or the recovery key is not right.", "Nama pengguna, alamat e-mel atau kunci pemulihan tidak betul.");
    if (!(await turnstileOK(env, body.turnstile, request, "recover"))) return fail(400, "The check that you are a person did not pass. Try again.", "Semakan bahawa anda manusia tidak lulus. Cuba lagi.");
    const u = await env.DB.prepare(ident.includes("@") ? "SELECT * FROM users WHERE email=?1" : "SELECT * FROM users WHERE username=?1").bind(ident).first();
    const username = u ? u.username : ident;
    const keyOK = same(await tokenHash(env, username, body.key), u ? u.token_hash : "-");
    if (!u || !keyOK) {
      if (u) await log(env, u.id, "recover_failed", null);
      return bad();
    }
    const badPw = await passwordProblem(username, body.new_password);
    if (badPw) return fail(400, ...badPw);
    const salt = hex(randomBytes(16));
    await env.DB.batch([
      env.DB.prepare("UPDATE users SET pass_hash=?1, pass_salt=?2, fails=0 WHERE id=?3").bind(await passwordHash(env, body.new_password, salt), salt, u.id),
      env.DB.prepare("DELETE FROM sessions WHERE user_id=?1").bind(u.id),
    ]);
    await log(env, u.id, "password_recovered", null);
    const s = await startSession(env, u.id);
    return json({ user: publicUser(u) }, 200, { "set-cookie": s.cookie });
  }

  if (path === "logout" && method === "POST") {
    const raw = cookieValue(request, SESSION) || cookieValue(request, "cb_session");
    if (raw) {
      const u = await currentUser(request, env);
      await env.DB.prepare("DELETE FROM sessions WHERE hash=?1").bind(await sha256(raw)).run();
      if (u) await log(env, u.id, "logout", null);
    }
    return json({ ok: true }, 200, { "set-cookie": NO_COOKIE });
  }

  if (path === "password" && method === "POST") {
    const u = await currentUser(request, env);
    if (!u) return signedIn(u);
    const ok = u.pass_hash ? same(await passwordHash(env, body.current, u.pass_salt), u.pass_hash) : same(await tokenHash(env, u.username, body.current), u.token_hash);
    if (!ok && !same(await tokenHash(env, u.username, body.current), u.token_hash)) return fail(401, "The current password is not right.", "Kata laluan semasa tidak betul.");
    const badPw = await passwordProblem(u.username, body.new_password);
    if (badPw) return fail(400, ...badPw);
    const salt = hex(randomBytes(16));
    const raw = cookieValue(request, SESSION) || cookieValue(request, "cb_session");
    await env.DB.batch([
      env.DB.prepare("UPDATE users SET pass_hash=?1, pass_salt=?2 WHERE id=?3").bind(await passwordHash(env, body.new_password, salt), salt, u.id),
      env.DB.prepare("DELETE FROM sessions WHERE user_id=?1 AND hash<>?2").bind(u.id, await sha256(raw)),
    ]);
    await log(env, u.id, u.pass_hash ? "password_changed" : "password_set", null);
    return json({ ok: true });
  }

  if (path === "recovery-key" && method === "POST") {
    const u = await currentUser(request, env);
    if (!u) return signedIn(u);
    if (!u.pass_hash || !same(await passwordHash(env, body.password, u.pass_salt), u.pass_hash)) return fail(401, "The password is not right.", "Kata laluan tidak betul.");
    const key = newToken();
    await env.DB.prepare("UPDATE users SET token_hash=?1 WHERE id=?2").bind(await tokenHash(env, u.username, key), u.id).run();
    await log(env, u.id, "recovery_key_new", null);
    return json({ recovery_key: key });
  }

  if (path === "profile" && method === "POST") {
    const u = await currentUser(request, env);
    if (!u) return signedIn(u);
    const name = clean(body.display_name).replace(/\s+/g, " ").trim().slice(0, 32) || u.username;
    const [pose, colour] = String(u.avatar || "stand-violet").split("-");
    let email = u.email || null;
    if (body.email !== undefined) {
      email = String(body.email || "").trim() ? emailOf(body.email) : null;
      if (String(body.email || "").trim() && !email) return fail(400, "This e-mail address is not valid.", "Alamat e-mel ini tidak sah.");
      if (email && email !== u.email && await env.DB.prepare("SELECT id FROM users WHERE email=?1 AND id<>?2").bind(email, u.id).first()) return fail(409, "This e-mail address is used by another account.", "Alamat e-mel ini digunakan oleh akaun lain.");
    }
    if (rude(name)) {
      const until = await strike(env, u, `display name: ${name}`);
      return fail(400, `This name is rude, so you cannot comment until ${new Date(until * 1000).toISOString().slice(0, 10)}.`,
                  `Nama ini kasar, jadi anda tidak boleh mengulas sehingga ${new Date(until * 1000).toISOString().slice(0, 10)}.`);
    }
    if (/choutes/i.test(name.replace(/\s/g, "")) || /^(admin|moderator|official|deleted account)$/i.test(name)) return fail(400, "This name cannot be used.", "Nama ini tidak boleh digunakan.");
    const bio = body.bio === undefined ? (u.bio || "") : clean(body.bio).replace(/\r\n?/g, "\n").replace(/\n{2,}/g, "\n").trim();
    if (bio.length > 160) return fail(400, "A bio has at most 160 characters.", "Bio mempunyai paling banyak 160 aksara.");
    if (bio && rude(bio)) {
      const until = await strike(env, u, `bio: ${bio}`);
      return fail(400, `This bio is rude, so you cannot comment until ${new Date(until * 1000).toISOString().slice(0, 10)}.`,
                  `Bio ini kasar, jadi anda tidak boleh mengulas sehingga ${new Date(until * 1000).toISOString().slice(0, 10)}.`);
    }
    if (/https?:\/\/|www\.|discord\.gg/i.test(bio)) return fail(400, "A bio cannot have links.", "Bio tidak boleh mempunyai pautan.");
    const gender = body.gender === undefined ? (u.gender || "") : ["male", "female"].includes(body.gender) ? body.gender : "";
    const usePreset = !!body.remove_picture;
    await env.DB.prepare("UPDATE users SET display_name=?1, bio=?2, gender=?3, email=?4 WHERE id=?5").bind(name, bio || null, gender || null, email, u.id).run();
    if (email !== (u.email || null)) await log(env, u.id, "email", email ? "e-mail address set" : "e-mail address removed");
    if (usePreset && u.avatar_key) {
      await env.IMG.delete(u.avatar_key).catch(() => {});
      await env.DB.prepare("UPDATE users SET avatar_key=NULL WHERE id=?1").bind(u.id).run();
      u.avatar_key = null;
    }
    if (name !== (u.display_name || u.username) || usePreset || bio !== (u.bio || "") || gender !== (u.gender || ""))
      await log(env, u.id, "profile", `name: ${name}; picture: ${usePreset ? "removed" : "kept"}; gender: ${gender || "-"}; bio: ${bio.slice(0, 80)}`);
    return json({ user: publicUser({ ...u, display_name: name, bio, gender, email }) });
  }

  if (path === "account/delete" && method === "POST") {
    const u = await currentUser(request, env);
    if (!u) return signedIn(u);
    const ok = u.pass_hash ? same(await passwordHash(env, body.password, u.pass_salt), u.pass_hash) : same(await tokenHash(env, u.username, body.password), u.token_hash);
    if (!ok) return fail(401, "The password is not right.", "Kata laluan tidak betul.");
    const ik = await ipKey(env, request);
    if (ik) await env.DB.prepare("INSERT INTO signups (ip_hash, kind, at) VALUES (?1, 'delete', ?2)").bind(ik, now()).run();
    await deleteUser(env, u.id, !!body.remove_comments);
    return json({ ok: true }, 200, { "set-cookie": NO_COOKIE });
  }

  if ((m = path.match(/^posts\/(\d+)\/comments$/))) {
    const postId = parseInt(m[1], 10);
    const post = await env.DB.prepare("SELECT id, slug FROM posts WHERE id=?1 AND published=1").bind(postId).first();
    if (!post) return fail(404, "No such post.", "Tiada hantaran ini.");
    const u = await currentUser(request, env);
    if (method === "GET") {
      const anon = u ? null : await anonId(request, env), ik = u ? null : await ipKey(env, request);
      const mineAnon = (k, id) => `(SELECT value FROM anon_reactions a WHERE a.kind='${k}' AND a.target_id=${id} AND (a.anon=?3 OR a.ip_hash=?4) ORDER BY a.at DESC LIMIT 1)`;
      const rows = (await env.DB.prepare(`SELECT c.id, c.body, c.created_at, c.user_id, c.parent_id, c.country, c.lang, c.is_admin, u.username, u.display_name, u.avatar, u.avatar_key, u.hue,
          ${RX("comment", "c.id", 1)} AS likes, ${RX("comment", "c.id", -1)} AS dislikes,
          COALESCE((SELECT value FROM reactions r WHERE r.kind='comment' AND r.target_id=c.id AND r.user_id=?2), ${mineAnon("comment", "c.id")}) AS mine
        FROM comments c LEFT JOIN users u ON u.id=c.user_id WHERE c.post_id=?1 AND c.deleted=0 ORDER BY c.created_at DESC LIMIT 500`).bind(postId, u ? u.id : 0, anon || "-", ik || "-").all()).results;
      const pr = await env.DB.prepare(`SELECT ${RX("post", "?1", 1)} AS likes, ${RX("post", "?1", -1)} AS dislikes,
          COALESCE((SELECT value FROM reactions WHERE kind='post' AND target_id=?1 AND user_id=?2), ${mineAnon("post", "?1")}) AS mine`).bind(postId, u ? u.id : 0, anon || "-", ik || "-").first();
      return json({ user: publicUser(u), post: pr, comments: rows.map((c) => ({
        id: c.id, parent_id: c.parent_id || 0, body: c.body, created_at: c.created_at, likes: c.likes, dislikes: c.dislikes, mine: c.mine,
        country: c.country || null, lang: c.lang || langOf(c.body), official: !!c.is_admin,
        deleted_account: !c.is_admin && !c.username, username: c.username || null, display_name: c.is_admin ? "Choutes Project" : c.username ? (c.display_name || c.username) : null,
        avatar: c.avatar || null, hue: c.username ? (c.hue == null ? hueOf(c.user_id) : c.hue) : null, avatar_url: c.avatar_key ? `/${c.avatar_key}` : null, own: !!u && !c.is_admin && c.user_id === u.id })) });
    }
    if (method === "POST") {
      if (!u) return fail(401, "Sign in to comment.", "Log masuk untuk mengulas.");
      if (u.blocked_until > now()) return blockedFail(u.blocked_until);
      const text = clean(body.body).replace(/\r\n?/g, "\n").replace(/\n{3,}/g, "\n\n").trim();
      if (text.length < 2) return fail(400, "The comment is empty.", "Ulasan kosong.");
      if (text.length > 1000) return fail(400, "A comment has at most 1000 characters.", "Ulasan mempunyai paling banyak 1000 aksara.");
      if (now() - u.last_comment < 20) return fail(429, "Wait a few seconds before the next comment.", "Tunggu beberapa saat sebelum ulasan seterusnya.");
      if (rude(text)) return blockedFail(await strike(env, u, `comment on /p/${post.slug}: ${text.slice(0, 120)}`));
      const why = moderate(text);
      if (why) {
        await log(env, u.id, "refused", `${why[2]} on /p/${post.slug}: ${text.slice(0, 140)}`);
        if (why[2] === "promo") return blockedFail(await strike(env, u, `promotion on /p/${post.slug}: ${text.slice(0, 120)}`));
        return fail(400, why[0], why[1]);
      }
      const t0 = now();
      const recent = await env.DB.prepare("SELECT COUNT(*) AS n, SUM(created_at>?2) AS ten, SUM(body=?3) AS same FROM comments WHERE user_id=?1 AND created_at>?4").bind(u.id, t0 - 600, text, t0 - DAY).first();
      if ((recent.ten || 0) >= 5) return fail(429, "You wrote 5 comments in the last 10 minutes. Wait a little before the next one.", "Anda menulis 5 ulasan dalam 10 minit lalu. Tunggu sebentar sebelum ulasan seterusnya.");
      if ((recent.n || 0) >= 40) return fail(429, "You wrote many comments today. Thank you; write more tomorrow.", "Anda menulis banyak ulasan hari ini. Terima kasih; tulis lagi esok.");
      if ((recent.same || 0) > 0 || await env.DB.prepare("SELECT id FROM comments WHERE post_id=?1 AND body=?2 AND created_at>?3 AND deleted=0").bind(postId, text, t0 - 3600).first())
        return fail(409, "The same comment was already posted.", "Ulasan yang sama sudah disiarkan.");
      let parent = 0;
      if (body.parent_id) {
        const pc = await env.DB.prepare("SELECT id, parent_id FROM comments WHERE id=?1 AND post_id=?2 AND deleted=0").bind(parseInt(body.parent_id, 10) || 0, postId).first();
        if (!pc) return fail(404, "The comment you answer does not exist any more.", "Ulasan yang anda balas tidak wujud lagi.");
        parent = pc.parent_id || pc.id;
      }
      const r = await env.DB.prepare("INSERT INTO comments (post_id, user_id, body, created_at, parent_id, country, lang) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7)").bind(postId, u.id, text, t0, parent, countryOf(request) || u.country || null, langOf(text)).run();
      await env.DB.prepare("UPDATE users SET last_comment=?1 WHERE id=?2").bind(now(), u.id).run();
      await log(env, u.id, "comment", `/p/${post.slug}#c${r.meta.last_row_id}: ${text.slice(0, 160)}`);
      return json({ id: r.meta.last_row_id });
    }
  }

  // The translation of a comment into English, Malay, or Chinese (Workers AI; kept, so each is made once).
  if ((m = path.match(/^comments\/(\d+)\/translate$/)) && method === "GET") {
    const to = new URL(request.url).searchParams.get("to");
    if (!["en", "ms", "zh"].includes(to)) return fail(400, "Not a language.", "Bukan bahasa.");
    const c = await env.DB.prepare("SELECT id, body, lang FROM comments WHERE id=?1 AND deleted=0").bind(parseInt(m[1], 10)).first();
    if (!c) return fail(404, "This comment does not exist any more.", "Ulasan ini tidak wujud lagi.");
    const from = c.lang || langOf(c.body);
    if (from === to) return json({ text: c.body, from, to });
    const kept = await env.DB.prepare("SELECT body FROM translations WHERE comment_id=?1 AND lang=?2").bind(c.id, to).first();
    if (kept) return json({ text: kept.body, from, to });
    if (!env.AI) return fail(503, "Translation is not available right now.", "Terjemahan tidak tersedia sekarang.");
    if (await limited(env, request, "translate")) return fail(429, "Too many translations from this connection. Wait a minute.", "Terlalu banyak terjemahan dari sambungan ini. Tunggu seminit.");
    try {
      const out = await env.AI.run("@cf/meta/m2m100-1.2b", { text: c.body, source_lang: from, target_lang: to });
      const text = clean(out && out.translated_text || "").trim().slice(0, 2000);
      if (!text) throw new Error("empty");
      await env.DB.prepare("INSERT OR REPLACE INTO translations (comment_id, lang, body, at) VALUES (?1, ?2, ?3, ?4)").bind(c.id, to, text, now()).run();
      return json({ text, from, to });
    } catch (e) { return fail(503, "Translation is not available right now. Try again later.", "Terjemahan tidak tersedia sekarang. Cuba lagi nanti."); }
  }

  // Report a comment to the maintainer: signed in, once per comment, not the own one.
  if ((m = path.match(/^comments\/(\d+)\/report$/)) && method === "POST") {
    const u = await currentUser(request, env);
    if (!u) return fail(401, "Sign in to report a comment.", "Log masuk untuk melaporkan ulasan.");
    const c = await env.DB.prepare("SELECT c.id, c.user_id, c.body, p.slug FROM comments c JOIN posts p ON p.id=c.post_id WHERE c.id=?1 AND c.deleted=0").bind(parseInt(m[1], 10)).first();
    if (!c) return fail(404, "This comment does not exist any more.", "Ulasan ini tidak wujud lagi.");
    if (c.user_id === u.id) return fail(400, "You cannot report your own comment.", "Anda tidak boleh melaporkan ulasan sendiri.");
    const reason = ["spam", "rude", "offtopic", "false", "other"].includes(body.reason) ? body.reason : null;
    if (!reason) return fail(400, "Choose a reason.", "Pilih sebab.");
    const note = clean(body.note).replace(/\s+/g, " ").trim().slice(0, 300);
    const today = (await env.DB.prepare("SELECT COUNT(*) AS n FROM reports WHERE reporter_id=?1 AND at>?2").bind(u.id, now() - DAY).first()).n;
    if (today >= 20) return fail(429, "You sent many reports today. Thank you; try again tomorrow.", "Anda telah menghantar banyak laporan hari ini. Terima kasih; cuba lagi esok.");
    const r = await env.DB.prepare("INSERT OR IGNORE INTO reports (comment_id, reporter_id, reason, note, at) VALUES (?1, ?2, ?3, ?4, ?5)").bind(c.id, u.id, reason, note || null, now()).run();
    if (r.meta.changes) await log(env, u.id, "report", `#c${c.id} on /p/${c.slug}: ${reason}${note ? " – " + note.slice(0, 100) : ""}`);
    return json({ ok: true, already: !r.meta.changes });
  }

  if ((m = path.match(/^users\/([a-z0-9_]{3,20})$/)) && method === "GET") {
    const p = await profileData(env, m[1]);
    return p ? json(p) : fail(404, "This user does not exist or was deleted.", "Pengguna ini tidak wujud atau telah dipadam.");
  }

  if ((m = path.match(/^comments\/(\d+)\/delete$/)) && method === "POST") {
    const u = await currentUser(request, env);
    if (!u) return signedIn(u);
    const r = await env.DB.prepare("UPDATE comments SET deleted=1 WHERE id=?1 AND user_id=?2").bind(parseInt(m[1], 10), u.id).run();
    if (r.meta.changes) await env.DB.prepare("UPDATE reports SET status='closed' WHERE comment_id=?1 AND status='open'").bind(parseInt(m[1], 10)).run();
    if (r.meta.changes) await log(env, u.id, "comment_deleted", `#c${m[1]}`);
    return json({ ok: true });
  }

  // Like or dislike: with an account, or without one (a random number in the cookie cb_anon, kept only as
  // a hash). Readers without an account are limited per connection by the RL binding (nothing is stored).
  if (path === "react" && method === "POST") {
    const u = await currentUser(request, env);
    const kind = body.kind === "comment" ? "comment" : body.kind === "post" ? "post" : null;
    const id = parseInt(body.id, 10), value = parseInt(body.value, 10);
    if (!kind || !(id > 0) || ![1, -1, 0].includes(value)) return fail(400, "Not a reaction.", "Bukan reaksi.");
    const exists = kind === "post"
      ? await env.DB.prepare("SELECT id FROM posts WHERE id=?1 AND published=1").bind(id).first()
      : await env.DB.prepare("SELECT id FROM comments WHERE id=?1 AND deleted=0").bind(id).first();
    if (!exists) return fail(404, "Not found.", "Tidak ditemui.");
    const headers = {};
    if (u) {
      if (value === 0) await env.DB.prepare("DELETE FROM reactions WHERE kind=?1 AND target_id=?2 AND user_id=?3").bind(kind, id, u.id).run();
      else await env.DB.prepare("INSERT INTO reactions (kind, target_id, user_id, value) VALUES (?1, ?2, ?3, ?4) ON CONFLICT(kind, target_id, user_id) DO UPDATE SET value=excluded.value").bind(kind, id, u.id, value).run();
      await log(env, u.id, "react", `${value === 1 ? "like" : value === -1 ? "dislike" : "undo"} ${kind} ${id}`);
    } else {
      let raw = cookieValue(request, ANON);
      if (!raw || !/^[A-Za-z0-9_-]{32}$/.test(raw)) {
        raw = b64url(randomBytes(24));
        headers["set-cookie"] = `${ANON}=${raw}; Path=/; Max-Age=${365 * DAY}; HttpOnly; Secure; SameSite=Strict`;
      }
      const anon = await sha256(`${env.PEPPER}:anon:${raw}`), ik = await ipKey(env, request);
      // The like of this browser, or else of this connection (a new browser, or cleared cookies, changes the
      // same like instead of adding one).
      const had = await env.DB.prepare("SELECT anon FROM anon_reactions WHERE kind=?1 AND target_id=?2 AND (anon=?3 OR ip_hash=?4) ORDER BY anon=?3 DESC, at DESC LIMIT 1").bind(kind, id, anon, ik || "-").first();
      const key = had ? had.anon : anon;
      if (value === 0) await env.DB.prepare("DELETE FROM anon_reactions WHERE kind=?1 AND target_id=?2 AND (anon=?3 OR (ip_hash=?4 AND ?4<>'-'))").bind(kind, id, key, ik || "-").run();
      else await env.DB.prepare("INSERT INTO anon_reactions (kind, target_id, anon, value, at, ip_hash) VALUES (?1, ?2, ?3, ?4, ?5, ?6) ON CONFLICT(kind, target_id, anon) DO UPDATE SET value=excluded.value, at=excluded.at, ip_hash=COALESCE(excluded.ip_hash, ip_hash)").bind(kind, id, key, value, now(), ik).run();
      if (had && value !== 0 && had.anon !== anon) headers["x-already"] = "1";
    }
    const c = await env.DB.prepare(`SELECT ${RX(kind, "?1", 1)} AS likes, ${RX(kind, "?1", -1)} AS dislikes`).bind(id).first();
    return json({ likes: c.likes || 0, dislikes: c.dislikes || 0, mine: value || null, already: headers["x-already"] === "1" }, 200, headers);
  }

  if (path.startsWith("admin/")) return adminApi(request, env, path.slice(6), body);
  return fail(404, "Unknown address.", "Alamat tidak diketahui.");
}

// The own picture of an account: PNG, JPEG, or WebP of at most 500 KB.
async function avatarUpload(request, env) {
  const u = await currentUser(request, env);
  if (!u) return signedIn(u);
  if (now() - (u.last_avatar || 0) < 30) return fail(429, "Wait a moment before the next picture.", "Tunggu sebentar sebelum gambar seterusnya.");
  const len = parseInt(request.headers.get("content-length") || "0", 10);
  if (len > 600 * 1024) return fail(413, "The picture is larger than 500 KB.", "Gambar lebih besar daripada 500 KB.");
  const form = await request.formData().catch(() => null);
  const file = form && form.get("file");
  if (!file || typeof file === "string") return fail(400, "No picture.", "Tiada gambar.");
  if (file.size > 500 * 1024) return fail(413, "The picture is larger than 500 KB.", "Gambar lebih besar daripada 500 KB.");
  const head = new Uint8Array(await file.slice(0, 12).arrayBuffer());
  let type = null, ext = null;
  if (head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47) { type = "image/png"; ext = "png"; }
  else if (head[0] === 0xff && head[1] === 0xd8 && head[2] === 0xff) { type = "image/jpeg"; ext = "jpg"; }
  else if (head[0] === 0x52 && head[1] === 0x49 && head[2] === 0x46 && head[3] === 0x46 && head[8] === 0x57 && head[9] === 0x45 && head[10] === 0x42 && head[11] === 0x50) { type = "image/webp"; ext = "webp"; }
  if (!type) return fail(400, "PNG, JPEG, or WebP only.", "PNG, JPEG atau WebP sahaja.");
  const key = `av/${u.id}-${b64url(randomBytes(6))}.${ext}`;
  await env.IMG.put(key, await file.arrayBuffer(), { httpMetadata: { contentType: type, cacheControl: "public, max-age=86400" } });
  if (u.avatar_key) await env.IMG.delete(u.avatar_key).catch(() => {});
  await env.DB.prepare("UPDATE users SET avatar_key=?1, last_avatar=?2 WHERE id=?3").bind(key, now(), u.id).run();
  await log(env, u.id, "picture", `${Math.round(file.size / 1024)} KB ${ext}`);
  return json({ avatar_url: `/${key}` });
}

// ---- the maintainer (Cloudflare Access) ----------------------------------------------------------------
function b64urlDecode(s) {
  s = s.replace(/-/g, "+").replace(/_/g, "/");
  const bin = atob(s + "===".slice((s.length + 3) % 4));
  return Uint8Array.from(bin, (c) => c.charCodeAt(0));
}
async function accessEmail(request, env) {
  const jwt = request.headers.get("cf-access-jwt-assertion");
  if (!jwt || !env.ACCESS_AUD) return null;
  const [h, p, s] = jwt.split(".");
  if (!h || !p || !s) return null;
  let header, payload;
  try { header = JSON.parse(new TextDecoder().decode(b64urlDecode(h))); payload = JSON.parse(new TextDecoder().decode(b64urlDecode(p))); } catch (e) { return null; }
  const aud = Array.isArray(payload.aud) ? payload.aud : [payload.aud];
  if (!aud.includes(env.ACCESS_AUD) || payload.iss !== `https://${TEAM}` || !(payload.exp > now())) return null;
  const certs = await fetch(`https://${TEAM}/cdn-cgi/access/certs`, { cf: { cacheTtl: 3600 } }).then((r) => r.json());
  const jwk = (certs.keys || []).find((k) => k.kid === header.kid);
  if (!jwk) return null;
  const key = await crypto.subtle.importKey("jwk", jwk, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
  const ok = await crypto.subtle.verify("RSASSA-PKCS1-v1_5", key, b64urlDecode(s), new TextEncoder().encode(`${h}.${p}`));
  return ok ? (payload.email || "maintainer") : null;
}
function slugify(s) {
  return String(s || "").toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9.]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 80);
}
async function adminApi(request, env, path, body) {
  let m2;
  const who = await accessEmail(request, env);
  if (!who) return fail(403, "Only the maintainer can do this.", "Hanya penyelenggara boleh melakukan ini.");
  const method = request.method;
  const url = new URL(request.url);
  let m;
  if (path === "overview" && method === "GET") {
    const t0 = now();
    const c = await env.DB.prepare(`SELECT (SELECT COUNT(*) FROM users) AS users, (SELECT COUNT(*) FROM users WHERE last_seen>?1) AS active_week,
      (SELECT COUNT(*) FROM users WHERE created_at>?1) AS new_week, (SELECT COUNT(*) FROM users WHERE blocked_until>?2) AS blocked,
      (SELECT COUNT(*) FROM comments WHERE deleted=0) AS comments, (SELECT COUNT(*) FROM comments WHERE created_at>?3 AND deleted=0) AS comments_day,
      (SELECT COUNT(*) FROM posts WHERE published=1) AS posts, (SELECT COUNT(*) FROM posts WHERE published=0) AS drafts,
      (SELECT COUNT(*) FROM reactions) + (SELECT COUNT(*) FROM anon_reactions) AS reactions, (SELECT COUNT(*) FROM reports WHERE status='open') AS reports, (SELECT COUNT(*) FROM events WHERE kind='rude' AND at>?1) AS rude_week`).bind(t0 - 7 * DAY, t0, t0 - DAY).first();
    const recent = (await env.DB.prepare("SELECT e.kind, e.detail, e.at, e.user_id, u.username FROM events e LEFT JOIN users u ON u.id=e.user_id ORDER BY e.id DESC LIMIT 40").all()).results;
    return json({ counts: c, recent, now: t0 });
  }
  if (path === "posts" && method === "GET") return json({ posts: (await env.DB.prepare("SELECT * FROM posts ORDER BY created_at DESC").all()).results });
  if (path === "posts" && method === "POST") {
    const p = body || {};
    const title = String(p.title_en || "").trim();
    if (!title) return fail(400, "The post needs a title.", "Hantaran perlukan tajuk.");
    if (!String(p.body_en || "").trim()) return fail(400, "The post needs a text.", "Hantaran perlukan teks.");
    const slug = slugify(p.slug || title) || `post-${now()}`;
    // The date and time of the post: a number (seconds), as sent by the editor; empty: now.
    const created = typeof p.created_at === "number" && p.created_at > 1e9 ? Math.floor(p.created_at)
      : p.created_at && /T\d\d:\d\d/.test(String(p.created_at)) ? Math.floor(new Date(p.created_at).getTime() / 1000) || now() : now();
    const f = ["title_en", "title_ms", "summary_en", "summary_ms", "body_en", "body_ms", "cover"].map((k) => (p[k] == null || p[k] === "" ? null : String(p[k])));
    const format = p.format === "html" ? "html" : "md";
    if (p.id) {
      await env.DB.prepare(`UPDATE posts SET slug=?1, title_en=?2, title_ms=?3, summary_en=?4, summary_ms=?5, body_en=?6, body_ms=?7, cover=?8,
          published=?9, created_at=?10, updated_at=?11, format=?12 WHERE id=?13`).bind(slug, ...f, p.published ? 1 : 0, created, now(), format, p.id).run();
      return json({ id: p.id, slug });
    }
    const dup = await env.DB.prepare("SELECT id FROM posts WHERE slug=?1").bind(slug).first();
    if (dup) return fail(409, "A post with this address exists already.", "Hantaran dengan alamat ini sudah wujud.");
    const r = await env.DB.prepare(`INSERT INTO posts (slug, title_en, title_ms, summary_en, summary_ms, body_en, body_ms, cover, published, created_at, updated_at, format)
        VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, ?12)`).bind(slug, ...f, p.published ? 1 : 0, created, now(), format).run();
    return json({ id: r.meta.last_row_id, slug });
  }
  if ((m = path.match(/^posts\/(\d+)\/delete$/)) && method === "POST") {
    const id = parseInt(m[1], 10);
    await env.DB.batch([
      env.DB.prepare("DELETE FROM reactions WHERE kind='comment' AND target_id IN (SELECT id FROM comments WHERE post_id=?1)").bind(id),
      env.DB.prepare("DELETE FROM anon_reactions WHERE kind='comment' AND target_id IN (SELECT id FROM comments WHERE post_id=?1)").bind(id),
      env.DB.prepare("DELETE FROM comments WHERE post_id=?1").bind(id),
      env.DB.prepare("DELETE FROM reactions WHERE kind='post' AND target_id=?1").bind(id),
      env.DB.prepare("DELETE FROM anon_reactions WHERE kind='post' AND target_id=?1").bind(id),
      env.DB.prepare("DELETE FROM posts WHERE id=?1").bind(id),
    ]);
    return json({ ok: true });
  }
  if (path === "preview" && method === "POST") return json({ html: bodyHTML({ format: body.format === "html" ? "html" : "md", body_en: body.text || "" }) });
  if ((m2 = path.match(/^comments\/(\d+)\/reply$/)) && method === "POST") {
    const c = await env.DB.prepare("SELECT id, parent_id, post_id FROM comments WHERE id=?1 AND deleted=0").bind(parseInt(m2[1], 10)).first();
    if (!c) return fail(404, "This comment does not exist any more.", "Ulasan ini tidak wujud lagi.");
    const text = clean(body.body).replace(/\r\n?/g, "\n").replace(/\n{3,}/g, "\n\n").trim();
    if (text.length < 2 || text.length > 2000) return fail(400, "A reply has 2 to 2000 characters.", "Balasan mempunyai 2 hingga 2000 aksara.");
    const r = await env.DB.prepare("INSERT INTO comments (post_id, user_id, body, created_at, parent_id, country, lang, is_admin) VALUES (?1, 0, ?2, ?3, ?4, NULL, ?5, 1)")
      .bind(c.post_id, text, now(), c.parent_id || c.id, langOf(text)).run();
    return json({ id: r.meta.last_row_id });
  }
  if (path === "comments" && method === "GET") {
    const rows = (await env.DB.prepare(`SELECT c.id, c.body, c.created_at, c.deleted, c.post_id, c.parent_id, c.is_admin, c.country, p.slug, u.id AS user_id, u.username, u.display_name, u.ip
        FROM comments c LEFT JOIN users u ON u.id=c.user_id JOIN posts p ON p.id=c.post_id ORDER BY c.created_at DESC LIMIT 300`).all()).results;
    return json({ comments: rows, now: now() });
  }
  if ((m = path.match(/^comments\/(\d+)\/delete$/)) && method === "POST") {
    await env.DB.prepare("UPDATE comments SET deleted=1 WHERE id=?1").bind(parseInt(m[1], 10)).run();
    await env.DB.prepare("UPDATE reports SET status='removed' WHERE comment_id=?1 AND status='open'").bind(parseInt(m[1], 10)).run();
    return json({ ok: true });
  }
  if (path === "reports" && method === "GET") {
    const rows = (await env.DB.prepare(`SELECT r.id, r.reason, r.note, r.at, r.status, r.comment_id, c.body, c.deleted, c.created_at AS comment_at, p.slug,
        a.id AS author_id, a.username AS author, r.reporter_id, b.username AS reporter,
        (SELECT COUNT(*) FROM reports x WHERE x.comment_id=r.comment_id) AS times
      FROM reports r JOIN comments c ON c.id=r.comment_id JOIN posts p ON p.id=c.post_id LEFT JOIN users a ON a.id=c.user_id LEFT JOIN users b ON b.id=r.reporter_id
      ORDER BY (r.status='open') DESC, r.at DESC LIMIT 300`).all()).results;
    return json({ reports: rows, now: now() });
  }
  if ((m = path.match(/^reports\/(\d+)\/(dismiss|remove)$/)) && method === "POST") {
    const r = await env.DB.prepare("SELECT * FROM reports WHERE id=?1").bind(parseInt(m[1], 10)).first();
    if (!r) return fail(404, "No such report.", "Tiada laporan ini.");
    if (m[2] === "remove") await env.DB.prepare("UPDATE comments SET deleted=1 WHERE id=?1").bind(r.comment_id).run();
    await env.DB.prepare("UPDATE reports SET status=?1 WHERE comment_id=?2 AND status='open'").bind(m[2] === "remove" ? "removed" : "dismissed", r.comment_id).run();
    return json({ ok: true });
  }
  if (path === "users" && method === "GET") {
    const q = (url.searchParams.get("q") || "").trim().toLowerCase().slice(0, 40);
    const rows = (await env.DB.prepare(`SELECT u.id, u.username, u.display_name, u.avatar, u.avatar_key, u.hue, u.email, u.ip, u.country, u.created_at, u.last_seen, u.blocked_until, u.strikes,
        (u.pass_hash IS NOT NULL) AS has_password,
        (SELECT COUNT(*) FROM comments c WHERE c.user_id=u.id AND c.deleted=0) AS comments,
        (SELECT COUNT(*) FROM reactions r WHERE r.user_id=u.id) AS reactions,
        (SELECT COUNT(*) FROM sessions s WHERE s.user_id=u.id AND s.expires>?2) AS sessions
      FROM users u WHERE (?1='' OR u.username LIKE '%' || ?1 || '%' OR lower(u.display_name) LIKE '%' || ?1 || '%' OR u.email LIKE '%' || ?1 || '%' OR u.ip LIKE ?1 || '%') ORDER BY u.last_seen DESC LIMIT 500`).bind(q, now()).all()).results;
    return json({ users: rows, now: now() });
  }
  if ((m = path.match(/^users\/(\d+)$/)) && method === "GET") {
    const id = parseInt(m[1], 10);
    const u = await env.DB.prepare(`SELECT id, username, display_name, avatar, avatar_key, hue, email, ip, country, reg_ip, reg_country, bio, gender, created_at, last_seen, blocked_until, strikes, last_strike, terms_at,
        (pass_hash IS NOT NULL) AS has_password, fails, last_fail FROM users WHERE id=?1`).bind(id).first();
    if (!u) return fail(404, "No such account.", "Tiada akaun ini.");
    const events = (await env.DB.prepare("SELECT kind, detail, at FROM events WHERE user_id=?1 ORDER BY id DESC LIMIT 300").bind(id).all()).results;
    const comments = (await env.DB.prepare("SELECT c.id, c.body, c.created_at, c.deleted, p.slug FROM comments c JOIN posts p ON p.id=c.post_id WHERE c.user_id=?1 ORDER BY c.created_at DESC LIMIT 200").bind(id).all()).results;
    const reactions = (await env.DB.prepare("SELECT kind, target_id, value FROM reactions WHERE user_id=?1 ORDER BY rowid DESC LIMIT 200").bind(id).all()).results;
    const sessions = (await env.DB.prepare("SELECT COUNT(*) AS n FROM sessions WHERE user_id=?1 AND expires>?2").bind(id, now()).first()).n;
    return json({ user: u, events, comments, reactions, sessions, now: now() });
  }
  if ((m = path.match(/^users\/(\d+)\/(block|signout|picture|rename|delete)$/)) && method === "POST") {
    const id = parseInt(m[1], 10), act = m[2];
    const u = await env.DB.prepare("SELECT * FROM users WHERE id=?1").bind(id).first();
    if (!u) return fail(404, "No such account.", "Tiada akaun ini.");
    if (act === "block") {
      const days = Math.max(0, Math.min(3650, parseInt(body.days, 10) || 0));
      await env.DB.prepare("UPDATE users SET blocked_until=?1 WHERE id=?2").bind(days ? now() + days * DAY : 0, id).run();
      await log(env, id, days ? "blocked_by_admin" : "unblocked_by_admin", days ? `${days} days` : null);
    } else if (act === "signout") {
      await env.DB.prepare("DELETE FROM sessions WHERE user_id=?1").bind(id).run();
      await log(env, id, "signed_out_by_admin", null);
    } else if (act === "picture") {
      if (u.avatar_key) await env.IMG.delete(u.avatar_key).catch(() => {});
      await env.DB.prepare("UPDATE users SET avatar_key=NULL WHERE id=?1").bind(id).run();
      await log(env, id, "picture_removed_by_admin", null);
    } else if (act === "rename") {
      await env.DB.prepare("UPDATE users SET display_name=username, bio=NULL WHERE id=?1").bind(id).run();
      await log(env, id, "name_reset_by_admin", u.display_name);
    } else if (act === "delete") {
      await deleteUser(env, id, body.comments === "delete");
    }
    return json({ ok: true });
  }
  return fail(404, "Unknown address.", "Alamat tidak diketahui.");
}
async function upload(request, env) {
  if (!(await accessEmail(request, env))) return fail(403, "Only the maintainer can do this.", "Hanya penyelenggara boleh melakukan ini.");
  const form = await request.formData().catch(() => null);
  const file = form && form.get("file");
  if (!file || typeof file === "string") return fail(400, "No picture.", "Tiada gambar.");
  const types = { "image/png": "png", "image/jpeg": "jpg", "image/webp": "webp", "image/gif": "gif" };
  const ext = types[file.type];
  if (!ext) return fail(400, "PNG, JPEG, WebP, or GIF only.", "PNG, JPEG, WebP atau GIF sahaja.");
  if (file.size > 10 * 1024 * 1024) return fail(400, "A picture has at most 10 MB.", "Gambar paling besar 10 MB.");
  const key = `img/${new Date().toISOString().slice(0, 10)}-${b64url(randomBytes(6))}.${ext}`;
  await env.IMG.put(key, file.stream(), { httpMetadata: { contentType: file.type, cacheControl: "public, max-age=31536000, immutable" } });
  return json({ url: `/${key}` });
}

// ---- every day: accounts not used for 30 days, old sessions, and the activity older than 90 days --------
async function daily(env) {
  const t0 = now();
  const old = (await env.DB.prepare("SELECT id FROM users WHERE MAX(COALESCE(last_seen, 0), created_at) < ?1 LIMIT 500").bind(t0 - 30 * DAY).all()).results;
  for (const u of old) await deleteUser(env, u.id, false);
  await env.DB.batch([
    env.DB.prepare("DELETE FROM sessions WHERE expires<?1").bind(t0),
    env.DB.prepare("DELETE FROM events WHERE at<?1").bind(t0 - 90 * DAY),
    env.DB.prepare("DELETE FROM signups WHERE at<?1").bind(t0 - 60 * DAY),
    env.DB.prepare("DELETE FROM translations WHERE comment_id IN (SELECT id FROM comments WHERE deleted=1)"),
  ]);
  return old.length;
}

// ---- requests ------------------------------------------------------------------------------------
async function assetProxy(request, url, ctx) {
  const r = await fetch(SITE + url.pathname + url.search, { cf: { cacheTtl: 86400, cacheEverything: true } });
  const h = new Headers(r.headers);
  h.delete("set-cookie");
  return new Response(r.body, { status: r.status, headers: h });
}
function staticFile(text, type) {
  return new Response(text, { headers: { "content-type": type, "cache-control": "public, max-age=604800", ...SECURITY } });
}
async function r2File(env, key, ctx) {
  const obj = await env.IMG.get(key);
  if (!obj) return null;
  const h = new Headers();
  obj.writeHttpMetadata(h);
  h.set("etag", obj.httpEtag);
  h.set("x-content-type-options", "nosniff");
  h.set("content-security-policy", "default-src 'none'; img-src 'self'; style-src 'unsafe-inline'");
  return new Response(obj.body, { headers: h });
}

export default {
  async fetch(request, env, ctx) {
    const res = await handle(request, env, ctx);
    // The country of the visitor (two letters from Cloudflare; nothing is kept): the page chooses
    // English, Malay, or Chinese with it until the visitor chooses a language.
    if (!(res.headers.get("content-type") || "").startsWith("text/html")) return res;
    const cc = countryOf(request);
    return new HTMLRewriter().on("html", { element(e) { e.setAttribute("data-cc", cc || ""); } }).transform(res);
  },
  async scheduled(event, env, ctx) {
    ctx.waitUntil(daily(env));
  },
};

async function handle(request, env, ctx) {
  {
    const url = new URL(request.url);
    const path = url.pathname;
    if (url.hostname !== "blog.choutes.com" && !url.hostname.endsWith(".workers.dev")) return Response.redirect(HOST + path + url.search, 301);
    try {
      if (path.startsWith("/api/")) {
        if (path === "/api/admin/upload" && request.method === "POST") return sameOrigin(request) ? upload(request, env) : fail(403, "Not allowed.", "Tidak dibenarkan.");
        return await api(request, env, ctx, path.slice(5));
      }
      if (request.method !== "GET" && request.method !== "HEAD") return new Response("405 Method Not Allowed\n", { status: 405 });
      if (path === "/" || path === "/index.html") return listPage(request, env, ctx);
      let m = path.match(/^\/p\/([a-z0-9.-]{1,100})\/?$/);
      if (m) return postPage(env, ctx, m[1]);
      if (path === "/account") return accountPage(ctx, env.TURNSTILE_SITE);
      if ((m = path.match(/^\/u\/([a-z0-9_]{3,20})\/?$/))) return profilePage(env, ctx, m[1]);
      if (path === "/admin" || path === "/admin/") return adminPage(ctx);
      if (path === "/feed.xml") return feed(request, env, ctx);
      if (path === `/static/blog.js`) return staticFile(CLIENT_JS, "text/javascript; charset=utf-8");
      if (path === `/static/admin.js`) return staticFile(ADMIN_JS, "text/javascript; charset=utf-8");
      if (path === `/static/blog.css`) return staticFile(BLOG_CSS, "text/css; charset=utf-8");
      if (path.startsWith("/assets/") || path === "/favicon.ico") return assetProxy(request, url, ctx);
      if ((m = path.match(/^\/((?:img|av)\/[A-Za-z0-9._-]+)$/))) return (await r2File(env, m[1], ctx)) || notFound(ctx);
      if (path === "/robots.txt") return new Response("User-agent: *\nDisallow: /admin\nDisallow: /api/\nDisallow: /account\n", { headers: { "content-type": "text/plain" } });
      return notFound(ctx);
    } catch (e) {
      return new Response("The news cannot be shown right now. Try again in a moment.\n", { status: 503, headers: { "content-type": "text/plain; charset=utf-8" } });
    }
  }
}
