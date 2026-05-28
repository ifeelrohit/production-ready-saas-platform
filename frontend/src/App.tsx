import { useMemo, useState } from "react";
import {
  Bell,
  Bot,
  CheckCircle2,
  ChevronRight,
  FileDown,
  FileText,
  Languages,
  Menu,
  MessageCircle,
  Moon,
  PanelRight,
  Plus,
  QrCode,
  IndianRupee,
  Search,
  Send,
  Smartphone,
  Sun,
  Tags,
  UserRoundCheck,
  WandSparkles,
  X,
} from "lucide-react";
import { Badge } from "./components/ui/badge";
import { Button } from "./components/ui/button";
import { Card } from "./components/ui/card";
import { Input } from "./components/ui/input";
import { activity, businesses, conversations, insights, invoices, modules } from "./data/demo";
import { t, type Locale } from "./lib/i18n";
import { cn, formatINR } from "./lib/utils";

function App() {
  const [active, setActive] = useState("command");
  const [dark, setDark] = useState(false);
  const [mobileNav, setMobileNav] = useState(false);
  const [selectedConversation, setSelectedConversation] = useState(conversations[0]);
  const [selectedBusiness, setSelectedBusiness] = useState(businesses[0]);
  const [sessionMobile, setSessionMobile] = useState("9876543210");
  const [sessionOtp, setSessionOtp] = useState("123456");
  const [sessionReady, setSessionReady] = useState(false);
  const [locale] = useState<Locale>("en");

  const totalRevenue = useMemo(() => businesses.reduce((sum, item) => sum + item.revenue, 0), []);

  return (
    <div className={cn(dark && "dark")}>
      <main className="min-h-screen bg-background text-foreground">
        <div className="flex min-h-screen">
          <aside className="hidden w-24 shrink-0 border-r border-border/70 bg-background/80 px-3 py-4 lg:block">
            <div className="mb-5 flex h-14 items-center justify-center rounded-lg bg-primary text-lg font-black text-primary-foreground shadow-glow">
              VA
            </div>
            <nav className="space-y-2">
              {modules.map((item) => {
                const Icon = item.icon;
                return (
                  <button
                    key={item.id}
                    title={item.label}
                    onClick={() => setActive(item.id)}
                    className={cn(
                      "group flex h-16 w-full flex-col items-center justify-center gap-1 rounded-lg text-xs font-semibold text-muted-foreground transition",
                      active === item.id ? "bg-secondary text-foreground shadow-sm" : "hover:bg-secondary/70"
                    )}
                  >
                    <Icon className="h-5 w-5" />
                    <span className="max-w-16 truncate">{item.label.split(" ")[0]}</span>
                  </button>
                );
              })}
            </nav>
          </aside>

          {mobileNav && (
            <div className="fixed inset-0 z-40 bg-background/95 p-4 lg:hidden">
              <div className="mb-4 flex items-center justify-between">
                <div className="text-xl font-black">VyaparAI CRM</div>
                <Button variant="ghost" size="icon" onClick={() => setMobileNav(false)} aria-label="Close menu">
                  <X className="h-5 w-5" />
                </Button>
              </div>
              <div className="grid gap-2">
                {modules.map((item) => {
                  const Icon = item.icon;
                  return (
                    <button
                      key={item.id}
                      onClick={() => {
                        setActive(item.id);
                        setMobileNav(false);
                      }}
                      className="flex items-center gap-3 rounded-lg border border-border p-4 text-left font-semibold"
                    >
                      <Icon className="h-5 w-5" />
                      {item.label}
                    </button>
                  );
                })}
              </div>
            </div>
          )}

          <section className="flex min-w-0 flex-1 flex-col">
            <header className="sticky top-0 z-30 border-b border-border/70 bg-background/82 px-4 py-3 backdrop-blur-xl md:px-6">
              <div className="flex items-center gap-3">
                <Button variant="ghost" size="icon" className="lg:hidden" onClick={() => setMobileNav(true)} aria-label="Open menu">
                  <Menu className="h-5 w-5" />
                </Button>
                <div className="min-w-0 flex-1">
                  <div className="flex flex-wrap items-center gap-2">
                    <h1 className="truncate text-xl font-black tracking-normal md:text-2xl">VyaparAI CRM</h1>
                    <Badge className="border-emerald-200 bg-emerald-50 text-emerald-800 dark:border-emerald-900 dark:bg-emerald-950 dark:text-emerald-200">
                      WhatsApp Business API
                    </Badge>
                    <Badge className="hidden sm:inline-flex">GST + Razorpay</Badge>
                  </div>
                  <p className="mt-1 text-sm text-muted-foreground">
                    Mobile-first MSME command center for sales, billing, GST, and collections.
                  </p>
                </div>
                <Button variant="outline" size="icon" title="Hindi-ready translations">
                  <Languages className="h-5 w-5" />
                </Button>
                <Button variant="outline" size="icon" title="Toggle theme" onClick={() => setDark(!dark)}>
                  {dark ? <Sun className="h-5 w-5" /> : <Moon className="h-5 w-5" />}
                </Button>
                <Button size="icon" title="Notifications">
                  <Bell className="h-5 w-5" />
                </Button>
              </div>
              <div className="mt-3 grid gap-2 rounded-lg border border-border bg-card/70 p-2 md:grid-cols-[160px_110px_auto_1fr] md:items-center">
                <Input
                  inputMode="numeric"
                  value={sessionMobile}
                  onChange={(event) => setSessionMobile(event.target.value)}
                  aria-label="Mobile number"
                  placeholder="Mobile number"
                />
                <Input
                  inputMode="numeric"
                  value={sessionOtp}
                  onChange={(event) => setSessionOtp(event.target.value)}
                  aria-label="OTP"
                  placeholder="OTP"
                />
                <Button variant={sessionReady ? "secondary" : "default"} onClick={() => setSessionReady(true)}>
                  <Smartphone className="h-4 w-4" />
                  {sessionReady ? "Session Active" : t(locale, "verifyOtp")}
                </Button>
                <div className="flex flex-wrap items-center gap-2 text-xs font-semibold text-muted-foreground md:justify-end">
                  <Badge>Business Owner</Badge>
                  <span>JWT + RBAC session</span>
                </div>
              </div>
            </header>

            <div className="grid flex-1 grid-cols-1 xl:grid-cols-[minmax(0,1fr)_360px]">
              <div className="min-w-0 p-4 md:p-6">
                {active === "command" && (
                  <CommandCenter totalRevenue={totalRevenue} selectedBusiness={selectedBusiness} setSelectedBusiness={setSelectedBusiness} />
                )}
                {active === "whatsapp" && (
                  <WhatsAppWorkspace selectedConversation={selectedConversation} setSelectedConversation={setSelectedConversation} />
                )}
                {active === "gst" && <GSTBillingCenter />}
                {active === "customers" && <CustomerManagement />}
                {active === "analytics" && <AnalyticsCenter totalRevenue={totalRevenue} />}
              </div>
              <aside className="border-t border-border/70 bg-background/55 p-4 xl:border-l xl:border-t-0">
                <ActionDock active={active} />
              </aside>
            </div>
          </section>
        </div>
      </main>
    </div>
  );
}

function MetricTile({ label, value, detail }: { label: string; value: string; detail: string }) {
  return (
    <Card className="glass animate-rise p-4">
      <p className="text-sm font-semibold text-muted-foreground">{label}</p>
      <div className="mt-3 text-2xl font-black">{value}</div>
      <p className="mt-2 text-sm text-muted-foreground">{detail}</p>
    </Card>
  );
}

function CommandCenter({
  totalRevenue,
  selectedBusiness,
  setSelectedBusiness,
}: {
  totalRevenue: number;
  selectedBusiness: (typeof businesses)[number];
  setSelectedBusiness: (value: (typeof businesses)[number]) => void;
}) {
  return (
    <div className="space-y-5">
      <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        <MetricTile label="Revenue under watch" value={formatINR(totalRevenue)} detail="Across 5 demo MSMEs and active WhatsApp pipeline." />
        <MetricTile label="Pending invoices" value="₹4,46,000" detail="18 invoices need collection action." />
        <MetricTile label="GST due alerts" value="6" detail="Reconciliation and HSN checks pending." />
        <MetricTile label="Team productivity" value="84%" detail="Measured from replies, follow-ups, and paid invoices." />
      </section>

      <section className="grid gap-5 2xl:grid-cols-[1.15fr_0.85fr]">
        <div className="rounded-xl border border-border bg-card p-4 shadow-panel">
          <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
            <div>
              <h2 className="text-lg font-black">MSME Operating Map</h2>
              <p className="text-sm text-muted-foreground">City-led command flow with live business health.</p>
            </div>
            <Button>
              <WandSparkles className="h-4 w-4" />
              Generate Plan
            </Button>
          </div>
          <div className="grid gap-3 md:grid-cols-5">
            {businesses.map((biz) => (
              <button
                key={biz.name}
                onClick={() => setSelectedBusiness(biz)}
                className={cn(
                  "min-h-44 rounded-lg border p-3 text-left transition hover:-translate-y-1 hover:shadow-panel",
                  selectedBusiness.name === biz.name ? "border-primary bg-primary/10" : "border-border bg-background/60"
                )}
              >
                <div className="flex items-start justify-between gap-2">
                  <div className="text-sm font-black">{biz.city}</div>
                  <span className="rounded-full bg-secondary px-2 py-1 text-xs font-bold">{biz.health}</span>
                </div>
                <div className="mt-8 text-sm font-semibold">{biz.name}</div>
                <p className="mt-1 text-xs text-muted-foreground">{biz.category}</p>
                <div className="mt-4 h-2 overflow-hidden rounded-full bg-muted">
                  <div className="h-full rounded-full bg-primary" style={{ width: `${biz.health}%` }} />
                </div>
                <p className="mt-3 text-sm font-black">{formatINR(biz.revenue)}</p>
              </button>
            ))}
          </div>
        </div>

        <div className="rounded-xl border border-border bg-card p-4 shadow-panel">
          <h2 className="text-lg font-black">AI Business Insights</h2>
          <div className="mt-4 space-y-3">
            {insights.map((item) => {
              const Icon = item.icon;
              return (
                <div key={item.title} className="flex gap-3 rounded-lg border border-border bg-background/60 p-3">
                  <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-md bg-secondary">
                    <Icon className="h-5 w-5" />
                  </div>
                  <div className="min-w-0 flex-1">
                    <div className="flex items-center justify-between gap-3">
                      <p className="font-bold">{item.title}</p>
                      <span className="text-sm font-black text-primary">{item.value}</span>
                    </div>
                    <p className="mt-1 text-sm text-muted-foreground">{item.detail}</p>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      </section>
    </div>
  );
}

function WhatsAppWorkspace({
  selectedConversation,
  setSelectedConversation,
}: {
  selectedConversation: (typeof conversations)[number];
  setSelectedConversation: (value: (typeof conversations)[number]) => void;
}) {
  return (
    <div className="grid min-h-[680px] gap-4 xl:grid-cols-[300px_minmax(0,1fr)_300px]">
      <Card className="overflow-hidden">
        <div className="border-b border-border p-3">
          <div className="relative">
            <Search className="pointer-events-none absolute left-3 top-2.5 h-4 w-4 text-muted-foreground" />
            <Input className="pl-9" placeholder="Search customer, GSTIN, tag" />
          </div>
        </div>
        <div className="scroll-soft max-h-[620px] overflow-auto p-2">
          {conversations.map((item) => (
            <button
              key={item.customer}
              onClick={() => setSelectedConversation(item)}
              className={cn(
                "mb-2 w-full rounded-lg border p-3 text-left transition",
                selectedConversation.customer === item.customer ? "border-primary bg-primary/10" : "border-border hover:bg-secondary/70"
              )}
            >
              <div className="flex items-center justify-between gap-2">
                <p className="font-black">{item.customer}</p>
                {item.unread > 0 && <span className="rounded-full bg-primary px-2 py-0.5 text-xs font-bold text-primary-foreground">{item.unread}</span>}
              </div>
              <p className="mt-1 text-sm text-muted-foreground">{item.city} · {item.label}</p>
              <div className="mt-3 flex items-center justify-between">
                <Badge>AI {item.score}</Badge>
                <span className="text-sm font-bold">{formatINR(item.amount)}</span>
              </div>
            </button>
          ))}
        </div>
      </Card>

      <Card className="flex min-w-0 flex-col overflow-hidden">
        <div className="flex items-center justify-between border-b border-border p-4">
          <div>
            <h2 className="font-black">{selectedConversation.customer}</h2>
            <p className="text-sm text-muted-foreground">{selectedConversation.intent}</p>
          </div>
          <Button variant="outline">
            <UserRoundCheck className="h-4 w-4" />
            Assign
          </Button>
        </div>
        <div className="flex-1 space-y-4 bg-secondary/30 p-4">
          <ChatBubble side="left" text="Can you send final rate with GST invoice? We need delivery this week." />
          <ChatBubble side="right" text="Yes. I am preparing a GST invoice with Razorpay UPI payment link." />
          <ChatBubble side="left" text="Please include HSN and company GST details." />
          <div className="rounded-lg border border-primary/30 bg-primary/10 p-3">
            <div className="mb-2 flex items-center gap-2 text-sm font-black">
              <Bot className="h-4 w-4" />
              AI suggested action
            </div>
            <p className="text-sm text-muted-foreground">Create GST invoice for {formatINR(selectedConversation.amount)} and send payment link via approved WhatsApp template.</p>
          </div>
        </div>
        <div className="border-t border-border p-3">
          <div className="flex gap-2">
            <Input placeholder="Type WhatsApp Business API reply" />
            <Button size="icon" aria-label="Send message">
              <Send className="h-5 w-5" />
            </Button>
          </div>
        </div>
      </Card>

      <Card className="p-4">
        <div className="flex items-center justify-between">
          <h2 className="font-black">AI Assistant</h2>
          <Badge>Live</Badge>
        </div>
        <div className="mt-4 space-y-3">
          {["Share GST invoice and payment link", "Offer dispatch confirmation after UPI", "Schedule follow-up at 11:30 AM"].map((item) => (
            <button key={item} className="flex w-full items-center justify-between rounded-lg border border-border bg-background/60 p-3 text-left text-sm font-semibold hover:bg-secondary">
              {item}
              <ChevronRight className="h-4 w-4" />
            </button>
          ))}
        </div>
        <div className="mt-5 rounded-lg border border-border bg-background/60 p-3">
          <div className="mb-2 flex items-center gap-2 font-black">
            <Tags className="h-4 w-4" />
            Labels
          </div>
          <div className="flex flex-wrap gap-2">
            <Badge>Hot Lead</Badge>
            <Badge>GST Buyer</Badge>
            <Badge>UPI Ready</Badge>
          </div>
        </div>
      </Card>
    </div>
  );
}

function ChatBubble({ side, text }: { side: "left" | "right"; text: string }) {
  return (
    <div className={cn("flex", side === "right" && "justify-end")}>
      <div className={cn("max-w-[78%] rounded-lg p-3 text-sm shadow-sm", side === "right" ? "bg-primary text-primary-foreground" : "bg-card")}>{text}</div>
    </div>
  );
}

function GSTBillingCenter() {
  return (
    <div className="grid gap-5 xl:grid-cols-[minmax(0,1fr)_360px]">
      <Card className="p-4">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div>
            <h2 className="text-lg font-black">GST Invoice Builder</h2>
            <p className="text-sm text-muted-foreground">HSN/SAC, CGST/SGST/IGST, PDF preview, and Razorpay links.</p>
          </div>
          <Button>
            <Plus className="h-4 w-4" />
            New Invoice
          </Button>
        </div>
        <div className="mt-5 grid gap-3">
          {invoices.map((item) => (
            <div key={item.id} className="grid gap-3 rounded-lg border border-border bg-background/60 p-3 md:grid-cols-[1fr_100px_130px_150px] md:items-center">
              <div>
                <p className="font-black">{item.id}</p>
                <p className="text-sm text-muted-foreground">{item.customer} · HSN {item.hsn}</p>
              </div>
              <div className="text-sm">
                <span className="text-muted-foreground">GST</span>
                <p className="font-bold">{formatINR(item.gst)}</p>
              </div>
              <div className="font-black">{formatINR(item.total)}</div>
              <Badge className={cn(item.status.includes("Overdue") && "border-red-200 bg-red-50 text-red-700 dark:border-red-900 dark:bg-red-950 dark:text-red-200")}>
                {item.status}
              </Badge>
            </div>
          ))}
        </div>
      </Card>
      <Card className="p-4">
        <h2 className="font-black">Invoice Preview</h2>
        <div className="mt-4 rounded-lg border border-border bg-background p-4">
          <div className="flex items-start justify-between">
            <div>
              <p className="text-xl font-black">Mahavir Traders</p>
              <p className="text-sm text-muted-foreground">GSTIN 23ABCDE1234F1Z5</p>
            </div>
            <IndianRupee className="h-8 w-8 text-primary" />
          </div>
          <div className="my-5 h-px bg-border" />
          <div className="space-y-2 text-sm">
            <Row label="Taxable value" value="₹1,05,932" />
            <Row label="CGST" value="₹9,534" />
            <Row label="SGST" value="₹9,534" />
            <Row label="Grand total" value="₹1,25,000" strong />
          </div>
        </div>
        <div className="mt-4 grid grid-cols-2 gap-2">
          <Button variant="outline">
            <FileDown className="h-4 w-4" />
            PDF
          </Button>
          <Button>
            <QrCode className="h-4 w-4" />
            Pay Link
          </Button>
        </div>
      </Card>
    </div>
  );
}

function Row({ label, value, strong }: { label: string; value: string; strong?: boolean }) {
  return (
    <div className="flex items-center justify-between">
      <span className="text-muted-foreground">{label}</span>
      <span className={cn("font-semibold", strong && "text-lg font-black text-primary")}>{value}</span>
    </div>
  );
}

function CustomerManagement() {
  return (
    <div className="space-y-5">
      <div className="grid gap-4 md:grid-cols-3">
        {businesses.slice(0, 3).map((biz) => (
          <Card key={biz.name} className="p-4">
            <div className="mb-4 flex items-center justify-between">
              <div className="flex h-11 w-11 items-center justify-center rounded-md bg-secondary font-black">{biz.name.slice(0, 2)}</div>
              <Badge>{biz.city}</Badge>
            </div>
            <h2 className="font-black">{biz.name}</h2>
            <p className="mt-1 text-sm text-muted-foreground">{biz.category}</p>
            <div className="mt-4 grid grid-cols-2 gap-2 text-sm">
              <Row label="Revenue" value={formatINR(biz.revenue)} />
              <Row label="Health" value={`${biz.health}%`} />
            </div>
          </Card>
        ))}
      </div>
      <Card className="p-4">
        <h2 className="text-lg font-black">Customer Ledger</h2>
        <div className="mt-4 grid gap-3">
          {conversations.map((item) => (
            <div key={item.customer} className="grid gap-3 rounded-lg border border-border bg-background/60 p-3 md:grid-cols-[1fr_130px_130px_120px] md:items-center">
              <div>
                <p className="font-black">{item.customer}</p>
                <p className="text-sm text-muted-foreground">GST details, payment history, WhatsApp interactions</p>
              </div>
              <Badge>{item.label}</Badge>
              <span className="font-black">{formatINR(item.amount)}</span>
              <span className="text-sm font-bold text-primary">AI {item.score}</span>
            </div>
          ))}
        </div>
      </Card>
    </div>
  );
}

function AnalyticsCenter({ totalRevenue }: { totalRevenue: number }) {
  return (
    <div className="space-y-5">
      <section className="grid gap-4 md:grid-cols-4">
        <MetricTile label="Revenue analytics" value={formatINR(totalRevenue)} detail="Indian-number formatted INR only." />
        <MetricTile label="GST analytics" value="₹1,14,820" detail="Net GST payable after reconciliation." />
        <MetricTile label="WhatsApp conversion" value="31.4%" detail="Chats that became GST invoices." />
        <MetricTile label="Collections" value="6.7 days" detail="Average invoice-to-payment cycle." />
      </section>
      <Card className="p-4">
        <h2 className="text-lg font-black">Collection Priority Board</h2>
        <div className="mt-5 grid gap-3 md:grid-cols-3">
          {conversations.map((item, index) => (
            <div key={item.customer} className="rounded-lg border border-border bg-background/60 p-4">
              <div className="mb-5 flex items-center justify-between">
                <Badge>Priority {index + 1}</Badge>
                <span className="font-black text-primary">{formatINR(item.amount)}</span>
              </div>
              <p className="font-black">{item.customer}</p>
              <p className="mt-2 text-sm text-muted-foreground">{item.intent}</p>
              <div className="mt-4 h-2 rounded-full bg-muted">
                <div className="h-full rounded-full bg-primary" style={{ width: `${item.score}%` }} />
              </div>
            </div>
          ))}
        </div>
      </Card>
    </div>
  );
}

function ActionDock({ active }: { active: string }) {
  return (
    <div className="sticky top-24 space-y-4">
      <Card className="glass p-4">
        <div className="mb-4 flex items-center justify-between">
          <h2 className="font-black">Action Dock</h2>
          <PanelRight className="h-5 w-5 text-primary" />
        </div>
        <div className="grid gap-2">
          <Button className="justify-start">
            <Smartphone className="h-4 w-4" />
            Send OTP Login
          </Button>
          <Button variant="outline" className="justify-start">
            <MessageCircle className="h-4 w-4" />
            WhatsApp Follow-up
          </Button>
          <Button variant="outline" className="justify-start">
            <FileText className="h-4 w-4" />
            GST Invoice
          </Button>
        </div>
      </Card>

      <Card className="p-4">
        <h2 className="font-black">Live Activity</h2>
        <div className="mt-4 space-y-3">
          {activity.map((item) => {
            const Icon = item.icon;
            return (
              <div key={item.text} className="flex gap-3">
                <div className="mt-1 flex h-8 w-8 shrink-0 items-center justify-center rounded-md bg-secondary">
                  <Icon className="h-4 w-4" />
                </div>
                <div>
                  <p className="text-sm font-semibold">{item.text}</p>
                  <p className="text-xs text-muted-foreground">{item.time} ago</p>
                </div>
              </div>
            );
          })}
        </div>
      </Card>

      <Card className="border-primary/30 bg-primary/10 p-4">
        <div className="mb-3 flex items-center gap-2 font-black">
          <CheckCircle2 className="h-5 w-5 text-primary" />
          Production Rails
        </div>
        <p className="text-sm text-muted-foreground">
          Active module: {active}. JWT, RBAC, MSG91, WhatsApp Business API, Razorpay, MongoDB, and audit logs are represented in the backend.
        </p>
      </Card>
    </div>
  );
}

export default App;
