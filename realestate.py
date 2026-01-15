arbat-real-estate/
├─ app/
│  ├─ layout.tsx
│  ├─ page.tsx                      // Home
│  ├─ properties/
│  │  ├─ page.tsx                   // Properties catalog
│  │  └─ [slug]/
│  │     └─ page.tsx                // Property details
│  ├─ about/
│  │  └─ page.tsx
│  ├─ services/
│  │  └─ page.tsx
│  ├─ contacts/
│  │  └─ page.tsx
│  ├─ (i18n)/
│  │  ├─ en/
│  │  │  └─ dictionary.ts
│  │  └─ ru/
│  │     └─ dictionary.ts
│  └─ api/
│     └─ contact/route.ts           // Contact form endpoint
├─ components/
│  ├─ layout/
│  │  ├─ Header.tsx
│  │  ├─ Footer.tsx
│  │  └─ LanguageSwitcher.tsx
│  ├─ ui/
│  │  ├─ Button.tsx
│  │  ├─ Card.tsx
│  │  ├─ Input.tsx
│  │  ├─ Select.tsx
│  │  └─ TextArea.tsx
│  ├─ forms/
│  │  ├─ ContactForm.tsx
│  │  └─ RequestDetailsForm.tsx
│  ├─ Hero.tsx
│  ├─ FeaturedProperties.tsx
│  ├─ PropertyFilters.tsx
│  ├─ PropertyCard.tsx
│  ├─ PropertyGallery.tsx
│  ├─ PropertyMap.tsx
│  └─ SEO.tsx                       // JSON-LD + OpenGraph
├─ lib/
│  ├─ i18n.ts
│  ├─ seo.ts
│  ├─ properties.ts                 // data access helpers
│  └─ utils.ts
├─ data/
│  └─ properties.json               // mock data
├─ public/
│  └─ images/
│     └─ properties/                // mock images
├─ styles/
│  └─ globals.css
├─ tailwind.config.js
├─ tsconfig.json
├─ package.json
└─ README.md
// tailwind.config.js
/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        white: "#ffffff",
        sand: "#F5EBDD",
        deepGreen: "#014421",
        gold: "#D4AF37",
        ink: "#0F172A",
      },
      fontFamily: {
        sans: ["Inter", "system-ui", "sans-serif"],
        display: ["Playfair Display", "serif"],
      },
      boxShadow: {
        soft: "0 10px 30px rgba(0,0,0,0.08)",
      },
    },
  },
  plugins: [],
};
// app/layout.tsx
import "./../styles/globals.css";
import { Header } from "@/components/layout/Header";
import { Footer } from "@/components/layout/Footer";
import { SEOJsonLD } from "@/components/SEO";

export const metadata = {
  title: "Arbat Real Estate — Luxury & Investment Real Estate in Phuket",
  description:
    "Arbat Real Estate — your trusted property partner in Thailand. Luxury villas, apartments, and investment properties in Phuket.",
  openGraph: {
    title: "Arbat Real Estate — Phuket",
    description:
      "Luxury & Investment Real Estate in Phuket. Expert consulting, legal support, and property management.",
    url: "https://arbat-realestate.com",
    siteName: "Arbat Real Estate",
    images: [{ url: "/og/hero.jpg", width: 1200, height: 630, alt: "Phuket view" }],
    locale: "en_US",
    type: "website",
  },
  alternates: {
    languages: {
      en: "/",
      ru: "/ru",
    },
  },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="bg-white text-ink">
        <SEOJsonLD />
        <Header />
        <main>{children}</main>
        <Footer />
      </body>
    </html>
  );
}
// components/SEO.tsx
export const SEOJsonLD = () => {
  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "RealEstateAgent",
    name: "Arbat Real Estate",
    areaServed: "Phuket, Thailand",
    telephone: "+66 096 968 1300",
    sameAs: [
      "https://www.instagram.com/arbat__realestate",
    ],
    address: {
      "@type": "PostalAddress",
      addressLocality: "Phuket",
      addressCountry: "TH",
    },
  };
  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }}
    />
  );
};
// app/page.tsx
"use client";
import { motion } from "framer-motion";
import Hero from "@/components/Hero";
import FeaturedProperties from "@/components/FeaturedProperties";

export default function HomePage() {
  return (
    <>
      <Hero />
      <section className="container mx-auto px-6 py-16">
        <FeaturedProperties />
        <div className="grid md:grid-cols-3 gap-8 mt-16">
          <motion.div initial={{ opacity: 0, y: 20 }} whileInView={{ opacity: 1, y: 0 }}>
            <h3 className="font-display text-xl text-deepGreen">Expertise</h3>
            <p className="text-sm text-ink/70">
              Decades of market knowledge in Phuket’s luxury and investment segments.
            </p>
          </motion.div>
          <motion.div initial={{ opacity: 0, y: 20 }} whileInView={{ opacity: 1, y: 0 }}>
            <h3 className="font-display text-xl text-deepGreen">Legal support</h3>
            <p className="text-sm text-ink/70">
              Full-cycle legal guidance—due diligence, contracts, and ownership structures.
            </p>
          </motion.div>
          <motion.div initial={{ opacity: 0, y: 20 }} whileInView={{ opacity: 1, y: 0 }}>
            <h3 className="font-display text-xl text-deepGreen">Investment analytics</h3>
            <p className="text-sm text-ink/70">
              ROI modeling, rental yield forecasts, and exit strategies tailored to you.
            </p>
          </motion.div>
        </div>
      </section>
    </>
  );
}
// components/Hero.tsx
"use client";
import { motion } from "framer-motion";
import Link from "next/link";

export default function Hero() {
  return (
    <section className="relative h-[70vh] md:h-[80vh]">
      <img
        src="/images/hero-phuket.jpg"
        alt="Phuket view"
        className="absolute inset-0 w-full h-full object-cover"
      />
      <div className="absolute inset-0 bg-ink/40" />
      <div className="relative container mx-auto px-6 h-full flex flex-col justify-center">
        <motion.h1
          className="font-display text-white text-4xl md:text-6xl max-w-3xl"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          Luxury & Investment Real Estate in Phuket
        </motion.h1>
        <motion.p
          className="text-sand mt-4 max-w-2xl"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          Arbat Real Estate — your trusted property partner in Thailand
        </motion.p>
        <motion.div className="mt-8 flex gap-4" initial={{ opacity: 0 }} animate={{ opacity: 1 }}>
          <Link href="/properties" className="bg-deepGreen text-white px-6 py-3 rounded">
            View Properties
          </Link>
          <Link href="/contacts" className="border border-gold text-gold px-6 py-3 rounded">
            Get Consultation
          </Link>
        </motion.div>
      </div>
    </section>
  );
}
// components/FeaturedProperties.tsx
import { getFeaturedProperties } from "@/lib/properties";
import PropertyCard from "./PropertyCard";

export default async function FeaturedProperties() {
  const properties = await getFeaturedProperties();
  return (
    <div className="grid md:grid-cols-3 gap-6">
      {properties.map((p) => (
        <PropertyCard key={p.id} property={p} />
      ))}
    </div>
  );
}
// app/properties/page.tsx
import PropertyFilters from "@/components/PropertyFilters";
import PropertyCard from "@/components/PropertyCard";
import { getAllProperties, filterProperties } from "@/lib/properties";

export default async function PropertiesPage({ searchParams }: { searchParams: any }) {
  const all = await getAllProperties();
  const filtered = filterProperties(all, {
    price: searchParams.price,
    district: searchParams.district,
    type: searchParams.type,
  });

  return (
    <section className="container mx-auto px-6 py-16">
      <h1 className="font-display text-3xl text-deepGreen mb-6">Properties</h1>
      <PropertyFilters />
      <div className="grid md:grid-cols-3 gap-6 mt-8">
        {filtered.map((p) => (
          <PropertyCard key={p.id} property={p} />
        ))}
      </div>
    </section>
  );
}
// components/PropertyFilters.tsx
"use client";
import { useRouter, useSearchParams } from "next/navigation";

export default function PropertyFilters() {
  const router = useRouter();
  const params = useSearchParams();

  const update = (key: string, value: string) => {
    const next = new URLSearchParams(params.toString());
    value ? next.set(key, value) : next.delete(key);
    router.push(`/properties?${next.toString()}`);
  };

  return (
    <div className="grid md:grid-cols-4 gap-4">
      <select className="border rounded p-2" onChange={(e) => update("type", e.target.value)}>
        <option value="">Type</option>
        <option value="villa">Villa</option>
        <option value="apartment">Apartment</option>
        <option value="investment">Investment</option>
      </select>
      <select className="border rounded p-2" onChange={(e) => update("district", e.target.value)}>
        <option value="">District</option>
        <option value="Kamala">Kamala</option>
        <option value="Patong">Patong</option>
        <option value="Bang Tao">Bang Tao</option>
      </select>
      <select className="border rounded p-2" onChange={(e) => update("price", e.target.value)}>
        <option value="">Price</option>
        <option value="0-300000">Up to $300k</option>
        <option value="300000-800000">$300k–$800k</option>
        <option value="800000-2000000">$800k–$2M</option>
      </select>
      <button className="bg-deepGreen text-white rounded p-2" onClick={() => router.push("/properties")}>
        Reset
      </button>
    </div>
  );
}
// components/PropertyCard.tsx
import Link from "next/link";

export default function PropertyCard({ property }: { property: any }) {
  return (
    <Link href={`/properties/${property.id}`} className="block rounded overflow-hidden shadow-soft">
      <img src={property.images[0]} alt={property.title} className="w-full h-48 object-cover" />
      <div className="p-4">
        <div className="flex items-center justify-between">
          <h3 className="font-display text-lg">{property.title}</h3>
          <span className="text-gold text-sm">{property.status}</span>
        </div>
        <p className="text-sm text-ink/70 mt-1">{property.district} • {property.type}</p>
        <div className="flex items-center justify-between mt-3">
          <span className="text-deepGreen font-semibold">${property.price.toLocaleString()}</span>
          <span className="text-ink/70 text-sm">ROI {property.roi}</span>
        </div>
      </div>
    </Link>
  );
}
// app/properties/[slug]/page.tsx
import PropertyGallery from "@/components/PropertyGallery";
import PropertyMap from "@/components/PropertyMap";
import RequestDetailsForm from "@/components/forms/RequestDetailsForm";
import { getPropertyById } from "@/lib/properties";

export default async function PropertyPage({ params }: { params: { slug: string } }) {
  const property = await getPropertyById(params.slug);
  if (!property) return <div className="container mx-auto px-6 py-16">Not found</div>;

  return (
    <section className="container mx-auto px-6 py-16">
      <div className="grid lg:grid-cols-3 gap-10">
        <div className="lg:col-span-2">
          <PropertyGallery images={property.images} />
          <h1 className="font-display text-3xl mt-6">{property.title}</h1>
          <p className="text-ink/70 mt-2">{property.description}</p>
          <div className="grid grid-cols-2 gap-4 mt-6">
            <div className="p-4 border rounded">
              <p className="text-sm text-ink/70">Price</p>
              <p className="text-deepGreen font-semibold">${property.price.toLocaleString()}</p>
            </div>
            <div className="p-4 border rounded">
              <p className="text-sm text-ink/70">ROI</p>
              <p className="text-deepGreen font-semibold">{property.roi}</p>
            </div>
            <div className="p-4 border rounded">
              <p className="text-sm text-ink/70">Installment</p>
              <p className="text-deepGreen font-semibold">{property.installment}</p>
            </div>
            <div className="p-4 border rounded">
              <p className="text-sm text-ink/70">Status</p>
              <p className="text-deepGreen font-semibold">{property.status}</p>
            </div>
          </div>
          <div className="mt-8">
            <h3 className="font-display text-xl">Location</h3>
            <PropertyMap location={property.location} />
          </div>
        </div>
        <aside>
          <RequestDetailsForm propertyId={property.id} />
        </aside>
      </div>
    </section>
  );
}
// components/PropertyGallery.tsx
"use client";
import { useState } from "react";

export default function PropertyGallery({ images }: { images: string[] }) {
  const [active, setActive] = useState(0);
  return (
    <div>
      <img src={images[active]} alt="" className="w-full h-80 object-cover rounded" />
      <div className="flex gap-3 mt-3">
        {images.map((src, i) => (
          <button
            key={src}
            onClick={() => setActive(i)}
            className={`h-16 w-24 rounded overflow-hidden border ${active === i ? "border-gold" : "border-transparent"}`}
          >
            <img src={src} alt="" className="w-full h-full object-cover" />
          </button>
        ))}
      </div>
    </div>
  );
}
// components/PropertyMap.tsx
"use client";
import { useEffect, useRef } from "react";

export default function PropertyMap({ location }: { location: { lat: number; lng: number } }) {
  const ref = useRef<HTMLDivElement>(null);

  useEffect(() => {
    // Example Leaflet init (swap with Google Maps if preferred)
    // const map = L.map(ref.current!).setView([location.lat, location.lng], 14);
    // L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png").addTo(map);
    // L.marker([location.lat, location.lng]).addTo(map);
  }, [location]);

  return <div ref={ref} className="w-full h-64 rounded border" />;
}
// components/forms/ContactForm.tsx
"use client";
import { useForm } from "react-hook-form";
import { z } from "zod";
import { zodResolver } from "@hookform/resolvers/zod";

const schema = z.object({
  name: z.string().min(2),
  email: z.string().email(),
  phone: z.string().min(6),
  message: z.string().min(10),
});

export default function ContactForm() {
  const { register, handleSubmit, formState: { errors, isSubmitting } } = useForm({
    resolver: zodResolver(schema),
  });

  const onSubmit = async (data: any) => {
    await fetch("/api/contact", {
      method: "POST",
      body: JSON.stringify(data),
    });
    alert("Thank you! We will contact you shortly.");
  };

  return (
    <form onSubmit={handleSubmit(onSubmit)} className="grid gap-4">
      <input className="border rounded p-2" placeholder="Name" {...register("name")} />
      {errors.name && <p className="text-red-600 text-sm">Please enter your name</p>}
      <input className="border rounded p-2" placeholder="Email" {...register("email")} />
      {errors.email && <p className="text-red-600 text-sm">Valid email required</p>}
      <input className="border rounded p-2" placeholder="Phone / WhatsApp" {...register("phone")} />
      {errors.phone && <p className="text-red-600 text-sm">Phone required</p>}
      <textarea className="border rounded p-2" placeholder="Message" rows={4} {...register("message")} />
      {errors.message && <p className="text-red-600 text-sm">Message too short</p>}
      <button disabled={isSubmitting} className="bg-deepGreen text-white rounded p-2">
        Send
      </button>
    </form>
  );
}
// app/api/contact/route.ts
import { NextResponse } from "next/server";

export async function POST(req: Request) {
  const body = await req.json();
  // TODO: integrate with CRM/API (HubSpot, Pipedrive, custom backend)
  // Include source page, UTM, language, and timestamp
  return NextResponse.json({ ok: true });
}
// components/forms/RequestDetailsForm.tsx
"use client";
import { useForm } from "react-hook-form";
import { z } from "zod";
import { zodResolver } from "@hookform/resolvers/zod";

const schema = z.object({
  name: z.string().min(2),
  email: z.string().email(),
  phone: z.string().min(6),
  message: z.string().optional(),
  propertyId: z.string(),
});

export default function RequestDetailsForm({ propertyId }: { propertyId: string }) {
  const { register, handleSubmit, formState: { errors, isSubmitting } } = useForm({
    resolver: zodResolver(schema),
    defaultValues: { propertyId },
  });

  const onSubmit = async (data: any) => {
    await fetch("/api/contact", { method: "POST", body: JSON.stringify(data) });
    alert("Request sent. Our team will reach out.");
  };

  return (
    <form onSubmit={handleSubmit(onSubmit)} className="grid gap-4 p-4 border rounded">
      <h3 className="font-display text-xl">Request details</h3>
      <input className="border rounded p-2" placeholder="Name" {...register("name")} />
      {errors.name && <p className="text-red-600 text-sm">Please enter your name</p>}
      <input className="border rounded p-2" placeholder="Email" {...register("email")} />
      {errors.email && <p className="text-red-600 text-sm">Valid email required</p>}
      <input className="border rounded p-2" placeholder="Phone / WhatsApp" {...register("phone")} />
      {errors.phone && <p className="text-red-600 text-sm">Phone required</p>}
      <textarea className="border rounded p-2" placeholder="Message (optional)" rows={3} {...register("message")} />
      <input type="hidden" {...register("propertyId")} />
      <button disabled={isSubmitting} className="bg-deepGreen text-white rounded p-2">
        Request
      </button>
    </form>
  );
}
// app/about/page.tsx
export default function AboutPage() {
  return (
    <section className="container mx-auto px-6 py-16">
      <h1 className="font-display text-3xl text-deepGreen">About Arbat Real Estate</h1>
      <p className="mt-4 text-ink/70">
        Mission: deliver exceptional value through curated luxury properties and investment-grade assets in Phuket.
      </p>
      <div className="grid md:grid-cols-2 gap-8 mt-8">
        <div>
          <h3 className="font-display text-xl">Values</h3>
          <ul className="list-disc ml-5 text-ink/70">
            <li>Integrity and transparency</li>
            <li>Client-first advisory</li>
            <li>Long-term partnerships</li>
          </ul>
        </div>
        <div>
          <h3 className="font-display text-xl">Experience in Thailand</h3>
          <p className="text-ink/70">
            Deep local network, legal expertise, and proven track record across Phuket’s prime districts.
          </p>
        </div>
      </div>
      <div className="mt-10">
        <h3 className="font-display text-xl">Why invest in Phuket</h3>
        <p className="text-ink/70">
          Strong tourism demand, resilient rental yields, and growing infrastructure—ideal for diversified portfolios.
        </p>
      </div>
    </section>
  );
}
// app/services/page.tsx
export default function ServicesPage() {
  return (
    <section className="container mx-auto px-6 py-16">
      <h1 className="font-display text-3xl text-deepGreen">Services</h1>
      <div className="grid md:grid-cols-2 gap-8 mt-8">
        <div className="p-6 border rounded">
          <h3 className="font-display text-xl">Property selection</h3>
          <p className="text-ink/70">Tailored shortlists based on lifestyle and investment goals.</p>
        </div>
        <div className="p-6 border rounded">
          <h3 className="font-display text-xl">Investment consulting</h3>
          <p className="text-ink/70">ROI analysis, rental strategies, and exit planning.</p>
        </div>
        <div className="p-6 border rounded">
          <h3 className="font-display text-xl">Legal support</h3>
          <p className="text-ink/70">Due diligence, contracts, and ownership structures.</p>
        </div>
        <div className="p-6 border rounded">
          <h3 className="font-display text-xl">Property management</h3>
          <p className="text-ink/70">Turnkey management for rentals and maintenance.</p>
        </div>
      </div>
    </section>
  );
}
// app/contacts/page.tsx
import ContactForm from "@/components/forms/ContactForm";

export default function ContactsPage() {
  return (
    <section className="container mx-auto px-6 py-16">
      <h1 className="font-display text-3xl text-deepGreen">Contacts</h1>
      <div className="grid md:grid-cols-2 gap-10 mt-8">
        <div>
          <ContactForm />
          <div className="mt-6 flex flex-col gap-3">
            <a href="tel:+660969681300" className="text-deepGreen underline">Call / WhatsApp: +66 096 968 1300</a>
            <a href="https://www.instagram.com/arbat__realestate" className="text-deepGreen underline">
              Instagram: @arbat__realestate
            </a>
          </div>
        </div>
        <div>
          <h3 className="font-display text-xl">Office map</h3>
          <div className="w-full h-64 border rounded">{/* Map embed or component */}</div>
        </div>
      </div>
    </section>
  );
}
// app/(i18n)/en/dictionary.ts
export default {
  heroTitle: "Luxury & Investment Real Estate in Phuket",
  heroSubtitle: "Arbat Real Estate — your trusted property partner in Thailand",
  viewProperties: "View Properties",
  getConsultation: "Get Consultation",
};
// app/(i18n)/ru/dictionary.ts
export default {
  heroTitle: "Элитная и инвестиционная недвижимость на Пхукете",
  heroSubtitle: "Arbat Real Estate — ваш надежный партнер по недвижимости в Таиланде",
  viewProperties: "Каталог объектов",
  getConsultation: "Получить консультацию",
};
// lib/i18n.ts
export async function getDictionary(lang: "en" | "ru") {
  const dict = lang === "ru"
    ? (await import("@/app/(i18n)/ru/dictionary")).default
    : (await import("@/app/(i18n)/en/dictionary")).default;
  return dict;
}
// lib/properties.ts
import data from "@/data/properties.json";

export async function getAllProperties() {
  return data;
}

export async function getFeaturedProperties() {
  return data.slice(0, 3);
}

export async function getPropertyById(id: string) {
  return data.find((p: any) => p.id === id);
}

export function filterProperties(list: any[], filters: { price?: string; district?: string; type?: string }) {
  let res = [...list];
  if (filters.type) res = res.filter((p) => p.type === filters.type);
  if (filters.district) res = res.filter((p) => p.district === filters.district);
  if (filters.price) {
    const [min, max] = filters.price.split("-").map(Number);
    res = res.filter((p) => p.price >= min && p.price <= max);
  }
  return res;
}
// data/properties.json (mock)
[
  {
    "id": "villa-ocean-view",
    "title": "Ocean View Luxury Villa",
    "type": "villa",
    "price": 1250000,
    "district": "Kamala",
    "roi": "8%",
    "status": "Ready",
    "images": ["/images/properties/villa1.jpg", "/images/properties/villa2.jpg"],
    "description": "Stunning 4-bedroom villa with panoramic sea views and private pool.",
    "installment": "Available",
    "location": { "lat": 7.9506, "lng": 98.2803 }
  },
  {
    "id": "apartment-city-center",
    "title": "Modern Apartment in City Center",
    "type": "apartment",
    "price": 320000,
    "district": "Patong",
    "roi": "6%",
    "status": "Off-plan",
    "images": ["/images/properties/apartment1.jpg"],
    "description": "1-bedroom apartment in a new development, close to all amenities.",
    "installment": "Available",
    "location": { "lat": 7.8916, "lng": 98.2964 }
  }
]
// components/layout/Header.tsx
"use client";
import Link from "next/link";
import LanguageSwitcher from "./LanguageSwitcher";

export function Header() {
  return (
    <header className="sticky top-0 z-50 bg-white/90 backdrop-blur border-b">
      <div className="container mx-auto px-6 h-16 flex items-center justify-between">
        <Link href="/" className="font-display text-deepGreen text-xl">Arbat Real Estate</Link>
        <nav className="flex items-center gap-6">
          <Link href="/properties">Properties</Link>
          <Link href="/about">About</Link>
          <Link href="/services">Services</Link>
          <Link href="/contacts">Contacts</Link>
          <LanguageSwitcher />
        </nav>
      </div>
    </header>
  );
}
// components/layout/Footer.tsx
export function Footer() {
  return (
    <footer className="border-t mt-16">
      <div className="container mx-auto px-6 py-10 grid md:grid-cols-3 gap-8">
        <div>
          <h4 className="font-display text-deepGreen">Arbat Real Estate</h4>
          <p className="text-ink/70 mt-2">Phuket, Thailand</p>
        </div>
        <div>
          <p className="text-ink/70">Phone / WhatsApp: +66 096 968 1300</p>
          <a className="text-deepGreen underline" href="https://www.instagram.com/arbat__realestate">
            Instagram: @arbat__realestate
          </a>
        </div>
        <div className="text-ink/70">
          <p>© {new Date().getFullYear()} Arbat Real Estate</p>
        </div>
      </div>
    </footer>
  );
}
// components/layout/LanguageSwitcher.tsx
"use client";
import { usePathname, useRouter } from "next/navigation";

export default function LanguageSwitcher() {
  const router = useRouter();
  const pathname = usePathname();
  const isRu = pathname.startsWith("/ru");

  const toggle = () => {
    if (isRu) router.push(pathname.replace("/ru", "") || "/");
    else router.push(`/ru${pathname === "/" ? "" : pathname}`);
  };

  return (
    <button onClick={toggle} className="text-ink/70 hover:text-deepGreen">
      {isRu ? "RU" : "EN"}
    </button>
  );
}
// components/ui/Button.tsx
export default function Button({ children, variant = "primary", ...props }: any) {
  const base = "px-6 py-3 rounded transition";
  const styles =
    variant === "primary"
      ? "bg-deepGreen text-white hover:bg-deepGreen/90"
      : "border border-gold text-gold hover:bg-sand";
  return (
    <button className={`${base} ${styles}`} {...props}>
      {children}
    </button>
  );
}
