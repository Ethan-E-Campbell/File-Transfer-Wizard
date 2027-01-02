import Link from "next/link";

const groups = [
  {
    title: "File operations",
    links: [
      { label: "Encrypt", href: "/encrypt" },
      { label: "Decrypt", href: "/decrypt" },
      { label: "Send", href: "/send" },
    ],
  },
  {
    title: "Keys",
    links: [
      { label: "Create keys", href: "/keys/create" },
      { label: "Import keys", href: "/keys/import" },
    ],
  },
  {
    title: "Schedules",
    links: [
      { label: "Outbound", href: "/schedules/outbound" },
      { label: "Inbound", href: "/schedules/inbound" },
      { label: "File watching", href: "/file-watching" },
    ],
  },
];

export default function Sidebar() {
  return (
    <aside className="border-b border-zinc-200 bg-white md:min-h-screen md:w-64 md:shrink-0 md:border-b-0 md:border-r">
      <Link href="/" className="block px-5 py-5">
        <span className="block text-lg font-bold text-zinc-900">FTW</span>
        <span className="text-sm text-zinc-500">File Transfer Wizard</span>
      </Link>

      <nav
        aria-label="Main navigation"
        className="flex gap-6 overflow-x-auto px-5 pb-4 md:block md:space-y-7 md:overflow-visible"
      >
        {groups.map((group) => (
          <section key={group.title} className="shrink-0">
            <h2 className="mb-2 text-xs font-semibold uppercase tracking-wide text-zinc-500">
              {group.title}
            </h2>
            <ul className="flex gap-3 md:block md:space-y-1">
              {group.links.map((link) => (
                <li key={link.href}>
                  <Link
                    href={link.href}
                    className="block whitespace-nowrap rounded-md px-3 py-2 text-sm text-zinc-700 hover:bg-zinc-100 hover:text-zinc-950"
                  >
                    {link.label}
                  </Link>
                </li>
              ))}
            </ul>
          </section>
        ))}
      </nav>
    </aside>
  );
}