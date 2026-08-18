import ComingSoon from '../../components/Common/ComingSoon';

const FEATURES = [
  {
    title: 'Personalized Styling',
    desc: 'Get outfit recommendations tailored to your taste, body type, and upcoming occasions.',
  },
  {
    title: 'Conversational Shopping',
    desc: 'Describe what you need in plain language — the concierge finds exactly the right pieces.',
  },
  {
    title: 'Smart Wardrobe Memory',
    desc: 'The concierge learns your preferences over time and suggests pieces that complement what you own.',
  },
];

export default function AIConciergePage() {
  return (
    <ComingSoon
      title="AI Personal Concierge"
      description="Your intelligent personal shopper is almost here. Experience curated fashion advice powered by AI — personalized to your unique style."
      features={FEATURES}
    />
  );
}
