# Toggle Switch UI (Version 2)

> A modern animated Toggle Switch widget for Metin2 UI.

This is the **second and improved version** of my old Toggle Switch system.

The original release was a simple animated switch inspired by a UI concept I came across. After using it for a while, I decided to redesign and extend it into a much more polished component with a cleaner layout, optional descriptions, and better usability.

---

# What's New in Version 2

## Modern Design

Version 2 comes with a completely redesigned layout that better matches modern game settings menus.

Features include:

* Modern toggle switch design
* Title + optional description
* Cleaner spacing
* Better alignment
* More professional appearance

---

## Optional Animated Description

When **CLIP_MASK** is available, Version 2 includes an animated subtitle that automatically scrolls long text when hovered.

This keeps the interface clean while still allowing long descriptions without breaking the layout.

---

## Two Versions Included

This package contains **both versions**.

### Version 1

A lightweight animated toggle switch.

Features:

* Animated ON/OFF switch
* Very easy integration
* Minimal dependencies
* Suitable for every client

---

### Version 2

An improved and redesigned version featuring:

* New modern layout
* Title + description
* Animated scrolling description
* Better overall UI
* Cleaner code organization

---

# Requirements

## Version 1

No special requirements.

Works on any client.

---

## Version 2

Requires **CLIP_MASK** (or any clipping/masking system).

The animated description uses clipping to keep overflowing text inside its container.

If your client does not support clipping, you can still use the fallback implementation, but the full experience is intended for clients with **CLIP_MASK** support.

---

# Usage

The class is intentionally designed to be almost identical to the default `CheckBox`.

Simply replace:

```python
ui.CheckBox()
```

with:

```python
ui.ToggleSwitch()
```

Everything else works nearly the same.

---

# Events

```python
self.toggle.SetEvent(
    ui.__mem_func__(self.SomeFunction),
    "ON_CHECK",
    True
)
```

```python
self.toggle.SetEvent(
    ui.__mem_func__(self.SomeFunction),
    "ON_UNCHECK",
    False
)
```

---

# Fix for Older Releases

Some early releases contained a typo:

```python
ON_UNCKECK
```

Simply replace it with:

```python
ON_UNCHECK
```

---

# Features

## Version 1

* Animated switch
* Lightweight
* Beginner friendly
* Easy integration
* Simple API

---

## Version 2

* Completely redesigned UI
* Modern appearance
* Optional subtitle
* Animated scrolling description
* CLIP_MASK support
* Cleaner layout
* Easy customization

---

# Preview

## Version 1 (Classic)

A lightweight animated toggle switch with a simple design and easy integration.

![](https://metin2.download/picture/NLmVsx88c5r7XJ9H633H5Nx9fTkRvl65/.gif)

---

## Version 2

A redesigned version featuring a modern layout, optional descriptions, and support for animated scrolling text when using **CLIP_MASK** (or any clipping system).

![](https://metin2.download/picture/TLXX7u0wxGXasv4qDq8WQ5Kccyq3j1st/.gif)

---

# Credits

Developed by **CONTROL**

## Discord

```text
control69
```

For more free and premium Metin2 systems, tools and resources:

🌐 https://pay2win-store.vercel.app/

🌐 https://metin2.dev/profile/32316-control/

---

Please keep the original credits if you redistribute this project.
