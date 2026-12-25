---
name: food-deliva-natural-persian-ux-writing
description: "Write natural Iranian Persian UX microcopy for DELIVA's student, courier, staff and supervisor products. Use for onboarding, OTP, buttons, errors, waiting states, pricing, empty states, dispatch, incidents and UI content reviews."
disable-model-invocation: true
---

## Imported skill compatibility

This is a local reference imported from another assistant's skill library.
Applicable system instructions, the user's authorization, and the current project's
rules take priority. Installation does not authorize commands, network requests,
deployment, production changes, or access to other projects. Paths, logging rules,
providers, and deployment targets belonging to DELIVA/Food apply only in that project.
Check actual tool availability before following assistant-specific examples. Do not
invent missing tools or bypass host approval/security controls. Report unavailable
integrations rather than claiming the workflow was executed.

# DELIVA — متن فارسی طبیعی و کاربردی

Read the owner product spec and `AI_SHARED/skills/ux-writing/SKILL.md`; then apply this local voice guide. The goal is a trustworthy, comprehensible campus service, not a promotional AI template.

## Voice and audience

- **Student:** conversational, warm but not overfriendly, unambiguous and brief. Prefer everyday campus vocabulary: «سانس»، «سلف»، «درخواست ارسال»، «مقصد»، «پیک»، «اقلام همراه». Use «تو/ـت» consistently only in student surfaces that already use it.
- **Courier:** short, action-first, outdoor/glanceable; clear next stop, item count, who receives, what to do on failure. Avoid long explanations while driving; never encourage interaction while riding.
- **Staff:** operational and concise, explicit status and consequence, time-sensitive instructions; distinguish action from observation.
- **Supervisor:** professional, exact financial/permission effects, reason and audit; minimal euphemisms, no decorative tone.

## Anti-AI-copy checks

1. Eliminate generic slogans, self-congratulation, marketing metaphors, repeated «تجربه‌ای بی‌نظیر»، «هوشمندانه»، «به دنیای ... خوش آمدید»، «سفری متفاوت»، «با خیال راحت» and ornamental English.
2. No invented availability, ETA, delivery confirmations, student identity, stock, payment success, campus approval, official SMS receipt or delivery evidence.
3. State one next action per CTA, mirror it in toast and error. Specific > polite filler. Prefer «انتخاب سانس» over «ادامه به مرحله بعدی» where the action is specific.
4. Show actual state: request accepted by API is not evidence that a real SMS reached the phone. Use «درخواست ارسال کد ثبت شد» if only provider acknowledgement is known; «کد ارسال شد» only when delivery semantics genuinely justify it.
5. Preserve meaning and scope: main meal is already reserved at IUT; DELIVA sells delivery and optional add-ons, not the university meal itself.
6. Critical/error tone stays calm, non-blaming and constructive. Give an actionable recovery: retry, choose another slot, correct phone, or contact support.
7. Never substitute a human-looking fake statistic/testimonial or made-up staff quote.

## Rewrite in context, not word-by-word

| Context | Avoid | Natural sample |
| --- | --- | --- |
| Student heading | «به تجربهٔ شگفت‌انگیز دلیوا خوش آمدید» | «غذات رو کجا برسونیم؟» |
| Student request | «فرآیند ثبت سفارش را آغاز نمایید» | «درخواست ارسال غذا» |
| Waiting for IUT | «سامانه هوشمند در حال پردازش است» | «داریم مشخصاتت رو از دانشگاه بررسی می‌کنیم…» |
| OTP | «لطفاً کد احراز هویت ۶ رقمی خود را وارد فرمایید» | «کد تأیید رو وارد کن»; digit count only when server config confirms it |
| Network failure | «خطای نامشخصی رخ داده است» | «ارتباط قطع شد. دوباره امتحان کن؛ اطلاعات واردشده‌ات باقی مونده.» (only if preserved) |
| Courier pickup | «اجرای عملیات دریافت مرسوله» | «بسته رو تحویل گرفتم» |
| Courier incident | «خطا در تسویه عملیات» | «بسته پیدا نشد» or explicit incident category |
| Staff triage | «بهینه‌سازی عملیات» | «سفارش‌های بدون پیک» |
| Supervisor permission | «انجام فرآیند مدیریت مجوزها» | «ویرایش دسترسی نقش» |

Samples are *style guides*, not blindly copied into all screens. Tie wording to backend semantics and local terminology; avoid uniform slogans/voice across all four roles.

## Persian typesetting/RTL

- Use correct «ی»، «ک»، nonbreaking half-space, Persian labels; avoid inappropriate Arabizi/Latin words. Do not sprinkle ZWNJ until it becomes unnatural.
- Labels, descriptions, toasts and content are RTL. Phone, username, student ID, OTP, coupon, UUID, monetary machine values or URLs use isolated LTR with `dir=ltr`/`bdi`; don't let numbers reorder sentences.
- Use Persian digits for visual presentation where appropriate while keeping canonical ASCII digits in data. Avoid hiding field content behind right-aligned numeric input.
- Keep CTA text short and stable; no truncation on 320–390px mobile viewports. Screen-reader status announces only actual changes.

## Per-flow review

For each revised screen, inspect actual state machine: loading, empty, success, delayed, invalid, denied, expired, offline, retry, and stale data. Write the copy into real UI strings; then review it in screenshots alongside typography, button hierarchy and motion. Report 3–5 highest-impact examples changed, not a dictionary of hundreds of strings. No fabricated success in preview or skeleton.
