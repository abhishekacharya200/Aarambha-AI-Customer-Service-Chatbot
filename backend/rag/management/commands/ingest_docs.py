import json
from django.core.management.base import BaseCommand
from rag.ingestor import DocumentIngestor


class Command(BaseCommand):
    help = 'Ingest documents into the RAG vector store'

    def add_arguments(self, parser):
        parser.add_argument('--file', type=str, help='Path to JSON file with documents')

    def handle(self, *args, **options):
        file_path = options.get('file')
        if file_path:
            with open(file_path, 'r') as f:
                documents = json.load(f)
        else:
            documents = [
    {
        "title": "Store Greeting & Location",
        "content": "Welcome to our store! We are located in Kathmandu, Nepal. We offer a wide variety of products including cleaning supplies, plastic materials, diapers, shampoo masks, brushes, and many more household essentials. Our goal is to provide quality items for your daily needs."
    },
    {
        "title": "Delivery Times",
        "content": "We deliver all over Nepal. Minimum delivery time is 1 day, maximum is 7 days depending on your location. If you are in Kathmandu, you will receive your order within 1 day. For other locations, delivery may take longer based on the distance and logistics."
    },
    {
        "title": "Return Policy",
        "content": "You can return any item within 30 days of purchase for a full refund. Items must be unused and in their original packaging. Please contact our support team to initiate a return."
    },
    {
        "title": "Cancel Order",
        "content": "Orders can be cancelled within 1 hour of placement. After that, please wait for delivery and use our standard return process. Cancellations are free of charge."
    },
    {
        "title": "Contact Support",
        "content": "Our support team is available Monday to Friday from 9am to 6pm (Nepal time). You can email us at support@example.com or call 1-800-555-0100. We also have a chat option on our website."
    },
    {
        "title": "Cleaning Products Available",
        "content": "We stock a full range of cleaning products: floor cleaners, disinfectant sprays, glass cleaners, kitchen degreasers, bathroom descalers, and eco-friendly options. All products are safe for home use."
    },
    {
        "title": "Plastic Materials",
        "content": "We sell various plastic materials including storage bins, containers, trash bags, plastic sheets, piping, and reusable food-grade plastic boxes. Most items are BPA-free and durable."
    },
    {
        "title": "Diapers",
        "content": "We offer disposable and cloth diapers for babies of all sizes. Our brands include premium and budget options, as well as eco-friendly biodegradable diapers. Sizes range from newborn to toddler."
    },
    {
        "title": "Shampoo Masks",
        "content": "We have a variety of shampoo masks (deep conditioning treatments) for different hair types: moisturizing, repair, volumizing, and color-protecting. Brands include both local and international labels."
    },
    {
        "title": "Brushes",
        "content": "We stock hair brushes (paddle, round, vented, detangling), toothbrushes (manual and electric heads), cleaning brushes for bottles and surfaces, and painting brushes. All are high quality."
    },
    {
        "title": "Delivery to Pokhara",
        "content": "Delivery to Pokhara typically takes 2-3 days because it is outside Kathmandu. The maximum is within 7 days. You can track your order once shipped."
    },
    {
        "title": "Delivery to Far Western Nepal (e.g., Dhangadhi)",
        "content": "For locations like Dhangadhi or Dadeldhura, delivery usually takes 5-7 days due to distance. We ensure safe packaging and use reliable courier partners. Minimum is still 1 day only for Kathmandu."
    },
    {
        "title": "Do you sell baby shampoo masks?",
        "content": "Yes, we have gentle, tear-free shampoo masks specially formulated for babies. They are mild and nourishing. Check our baby care section online or in our Kathmandu store."
    },
    {
        "title": "Eco-friendly cleaning products",
        "content": "Absolutely. We offer plant-based, biodegradable cleaning liquids, reusable microfiber cloths, and plastic-free scrubbers. Ask our staff for recommendations."
    },
    {
        "title": "Bulk purchase discounts",
        "content": "Yes, we offer discounts on bulk orders of cleaning supplies, plastic materials, diapers, and brushes. Contact our support for a custom quote. Minimum bulk order is 10 units per item."
    },
    {
        "title": "Store hours in Kathmandu",
        "content": "Our physical store in Kathmandu is open 7 days a week from 10am to 7pm. You can walk in to browse our full range of products including all cleaning, plastic, baby, and personal care items."
    },
    {
        "title": "Payment methods",
        "content": "We accept cash on delivery (COD), bank transfer, eSewa, Khalti, credit/debit cards, and mobile payments. For online orders, all major methods are supported."
    }
]

        ingestor = DocumentIngestor()
        count = ingestor.ingest(documents)
        self.stdout.write(self.style.SUCCESS(f'Successfully ingested {count} documents'))
