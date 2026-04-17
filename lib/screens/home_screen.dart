import 'package:flutter/material.dart';
import '../widgets/primary_action_card.dart';
import '../widgets/secondary_action_card.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(20.0),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              _buildHeader(context),
              const SizedBox(height: 32),
              PrimaryActionCard(
                title: 'Start New Estimation',
                icon: Icons.solar_power,
                onTap: () {
                  // TODO: Implement navigation to the ML upload screen
                  debugPrint('Navigating to Upload Screen');
                },
              ),
              const SizedBox(height: 32),
              Text(
                'Dashboard',
                style: Theme.of(context).textTheme.titleLarge?.copyWith(
                      fontWeight: FontWeight.bold,
                    ),
              ),
              const SizedBox(height: 16),
              GridView.count(
                crossAxisCount: 2,
                shrinkWrap: true,
                physics: const NeverScrollableScrollPhysics(),
                mainAxisSpacing: 16,
                crossAxisSpacing: 16,
                childAspectRatio: 1.1,
                children: [
                  SecondaryActionCard(
                    title: 'History',
                    icon: Icons.history,
                    onTap: () {
                      // TODO: Navigate to History
                    },
                  ),
                  SecondaryActionCard(
                    title: 'Solar Tips',
                    icon: Icons.lightbulb_outline,
                    onTap: () {
                      // TODO: Navigate to Tips
                    },
                  ),
                  SecondaryActionCard(
                    title: 'Weather',
                    icon: Icons.cloud_outlined,
                    onTap: () {
                      // TODO: Navigate to Weather
                    },
                  ),
                  SecondaryActionCard(
                    title: 'Settings',
                    icon: Icons.settings_outlined,
                    onTap: () {
                      // TODO: Navigate to Settings
                    },
                  ),
                ],
              ),
            ],
          ),
        ),
      ),
      bottomNavigationBar: NavigationBar(
        selectedIndex: 0,
        onDestinationSelected: (int index) {
          // TODO: Implement bottom navigation logic
        },
        destinations: const [
          NavigationDestination(
            icon: Icon(Icons.home_outlined),
            selectedIcon: Icon(Icons.home),
            label: 'Home',
          ),
          NavigationDestination(
            icon: Icon(Icons.analytics_outlined),
            selectedIcon: Icon(Icons.analytics),
            label: 'Analytics',
          ),
          NavigationDestination(
            icon: Icon(Icons.person_outline),
            selectedIcon: Icon(Icons.person),
            label: 'Profile',
          ),
        ],
      ),
    );
  }

  Widget _buildHeader(BuildContext context) {
    return Row(
      mainAxisAlignment: MainAxisAlignment.spaceBetween,
      children: [
        Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              'Welcome back,',
              style: Theme.of(context).textTheme.titleMedium?.copyWith(
                    color: Theme.of(context).colorScheme.onSurfaceVariant,
                  ),
            ),
            Text(
              'Alex', // TODO: Replace with dynamic user name
              style: Theme.of(context).textTheme.headlineMedium?.copyWith(
                    fontWeight: FontWeight.bold,
                    color: Theme.of(context).colorScheme.onSurface,
                  ),
            ),
          ],
        ),
        CircleAvatar(
          radius: 28,
          backgroundColor: Theme.of(context).colorScheme.primaryContainer,
          // TODO: Replace child with backgroundImage for user profile picture
          child: Icon(
            Icons.person,
            size: 32,
            color: Theme.of(context).colorScheme.onPrimaryContainer,
          ),
        ),
      ],
    );
  }
}