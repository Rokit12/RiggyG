from django import template
from django.utils.safestring import mark_safe

register = template.Library()

ICONS = {
    "edu": '<path d="M4 18l20-9 20 9-20 9z" fill="#00653a"/><path d="M12 22v9c0 3 6 6 12 6s12-3 12-6v-9l-12 5z" fill="#0e7a49"/><path d="M42 19v12" stroke="#c8102e" stroke-width="3"/>',
    "health": '<rect x="6" y="6" width="36" height="36" rx="8" fill="#00653a"/><path d="M20 13h8v7h7v8h-7v7h-8v-7h-7v-8h7z" fill="#fff"/>',
    "house": '<path d="M6 24L24 8l18 16" fill="none" stroke="#00653a" stroke-width="4"/><rect x="11" y="22" width="26" height="20" fill="#0e7a49"/><rect x="20" y="30" width="8" height="12" fill="#fff"/><path d="M8 40l32-30" stroke="#c8102e" stroke-width="4"/>',
    "pay": '<rect x="6" y="10" width="36" height="28" rx="3" fill="#00653a"/><rect x="11" y="16" width="18" height="3" fill="#fff"/><rect x="11" y="23" width="12" height="3" fill="#fff"/><circle cx="34" cy="28" r="6" fill="#c8102e"/>',
    "debt": '<path d="M6 40h36" stroke="currentColor" stroke-width="3"/><rect x="9" y="14" width="7" height="26" fill="#c8102e"/><rect x="20" y="20" width="7" height="20" fill="#0e7a49"/><rect x="31" y="27" width="7" height="13" fill="#00653a"/>',
    "sec": '<path d="M24 5l16 6v12c0 10-7 17-16 20-9-3-16-10-16-20V11z" fill="#00653a"/><path d="M17 24l5 5 9-10" fill="none" stroke="#fff" stroke-width="4"/>',
    "farm": '<path d="M24 42V16" stroke="#00653a" stroke-width="3"/><path d="M24 22c-8 0-12-5-12-11 8 0 12 5 12 11zM24 30c8 0 12-5 12-11-8 0-12 5-12 11zM24 38c-8 0-12-5-12-11 8 0 12 5 12 11z" fill="#0e7a49"/><path d="M8 42h32" stroke="#c8102e" stroke-width="3"/>',
}


@register.simple_tag
def pledge_icon(name):
    """Fixed, trusted SVG markup for a pledge icon key."""
    body = ICONS.get(name, ICONS["edu"])
    return mark_safe(f'<svg viewBox="0 0 48 48" aria-hidden="true">{body}</svg>')
